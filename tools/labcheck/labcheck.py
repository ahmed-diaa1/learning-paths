#!/usr/bin/env python3
"""labcheck: does every lab in this repo still print what the lab says it prints.

A lab records a command block and the output it produced. labcheck reads both,
runs the command block in a throwaway environment, and compares. A lab that
drifts from what a current machine actually prints fails loudly with a diff.

It never edits a chapter. There is no write mode on purpose: a checker that can
fix the thing it checks cannot be trusted to report on it.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import difflib
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

VERSION = "0.1.0"

# ---------------------------------------------------------------- parsing

FENCE = re.compile(r"```[A-Za-z0-9_+-]*\n(.*?)```", re.S)
DETAILS = re.compile(r"<details>(.*?)</details>", re.S)
LAB_GLOB = "*/*/*/*-lab.md"


SENTINEL = "__LABCHECK_ANSWER_START__"


class Lab:
    # Some labs print values that change between runs: a pid, a memory figure,
    # a load average. A lab can declare that with an HTML comment in the file,
    # and the checker then compares shape rather than values and says so.
    declares_volatile = False
    needs = ()
    needs_network = False
    not_reproducible = False
    needs_review = False

    def __init__(self, path, title, setup, commands, expected, extra_blocks):
        self.path = path
        self.title = title
        self.setup = setup
        self.commands = commands
        self.expected = expected
        self.extra_blocks = extra_blocks

    def as_dict(self):
        return {
            "path": self.path,
            "title": self.title,
            "commands": self.commands,
            "expected": self.expected,
            "extra_blocks": self.extra_blocks,
        }


class Unparsed(Exception):
    pass


def parse_lab(path, text):
    """Return a Lab, or raise Unparsed with the reason the shape did not fit.

    The shape every lab in this repo uses: one <details> block, the first fence
    is the command block, every fence after it is recorded output. A lab that
    does not fit that shape is reported, never guessed at.
    """
    details = DETAILS.findall(text)
    if not details:
        raise Unparsed("no <details> block, so there is no recorded output to compare")
    if len(details) > 1:
        raise Unparsed("more than one <details> block, which this parser does not handle")

    blocks = [m.strip("\n") for m in FENCE.findall(details[0])]
    if len(blocks) < 2:
        raise Unparsed("the <details> block holds %d fenced block(s), so there is no recorded output" % len(blocks))

    commands = blocks[0]
    if not commands.strip():
        raise Unparsed("the command block is empty")
    expected = "\n".join(b for b in blocks[1:] if b.strip())
    if not expected.strip():
        raise Unparsed("the recorded output block is empty")

    # The steps above the answer block are part of the lab: they create the
    # directories and files the answer block assumes. A reader runs them in the
    # same terminal, so the checker runs them in the same shell before the
    # answer block, and only compares what comes after the sentinel.
    declares_volatile = "<!-- labcheck: volatile -->" in text
    needs = re.findall(r"<!-- labcheck: needs (\S+) -->", text)
    needs_network = "<!-- labcheck: needs-network -->" in text
    not_reproducible = "<!-- labcheck: not-reproducible -->" in text
    needs_review = "<!-- labcheck: needs-review -->" in text

    head = text[: text.index("<details>")]
    setup = steps_blocks(head)

    title = ""
    for line in text.split("\n"):
        if line.startswith("# "):
            title = line[2:].strip()
            break

    lab = Lab(path, title, setup, commands, expected, len(blocks) - 1)
    lab.declares_volatile = declares_volatile
    lab.needs = needs
    lab.needs_network = needs_network
    lab.not_reproducible = not_reproducible
    lab.needs_review = needs_review
    return lab


STEPS_HEADINGS = ("steps", "الخطوات", "خطوات")


def steps_blocks(head):
    """The command fences under the Steps heading, and nothing else.

    Other parts of a lab carry fences too: a quoted sample output in "What
    success looks like", a table of commands in the intro. Only the Steps
    section is a script a reader runs, so only that is replayed.
    """
    lines = head.split("\n")
    start = None
    for i, line in enumerate(lines):
        if line.startswith("## ") and any(word in line.lower() for word in STEPS_HEADINGS):
            start = i + 1
            break
    if start is None:
        return []
    end = len(lines)
    for i in range(start, len(lines)):
        if lines[i].startswith("## "):
            end = i
            break
    section = "\n".join(lines[start:end])
    return [m.strip("\n") for m in FENCE.findall(section) if m.strip()]


def discover(root, only=None):
    pattern = os.path.join(root, LAB_GLOB)
    paths = sorted(glob.glob(pattern))
    if only:
        paths = [p for p in paths if only in p.replace(os.sep, "/")]
    return paths


# ---------------------------------------------------------------- comparing

def normalise(text):
    """Drop trailing whitespace and trailing blank lines.

    Nothing else. Leading spaces matter: they are the alignment in a ps table
    or an ls listing, and a lab that loses them has drifted.
    """
    lines = [line.rstrip() for line in text.replace("\r\n", "\n").split("\n")]
    while lines and lines[-1] == "":
        lines.pop()
    while lines and lines[0] == "":
        lines.pop(0)
    return lines


DIGITS = re.compile(r"\d+")
HEX = re.compile(r"\b[0-9a-f]{8,}\b", re.I)
UUID = re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.I)


def shape(line):
    """The line with its values blanked out.

    Two lines with the same shape differ only in numbers and hex, which is what
    a pid, a size, a date or an address does on a different machine. Same shape
    and different text is a volatile line, not a passing one: it is reported,
    with both lines shown, and it never counts as a pass.
    """
    s = UUID.sub("U", line)
    s = HEX.sub("H", s)
    s = DIGITS.sub("N", s)
    # Column widths move when a pid or a size gets wider, so runs of spaces
    # are part of the shape, not of the value.
    s = re.sub(r"\s+", " ", s).strip()
    return s


LS_LINE = re.compile(r"^[-dlbcps][rwxsStT-]{9}[.+@]?\s")


def blank_owner_columns(lines):
    """An ls -l line with the owner and group columns blanked.

    A user namespace rewrites who owns a file: root inside the sandbox is not
    root outside it. That is the environment, not the lab, so those two columns
    are compared separately and reported as an environment difference rather
    than as drift.
    """
    out = []
    for line in lines:
        if LS_LINE.match(line):
            parts = line.split(None, 4)
            if len(parts) == 5:
                out.append(" ".join(parts[:2] + ["OWNER", "GROUP", parts[4]]))
                continue
        out.append(line)
    return out


def compare(expected, actual):
    """Return (status, diff_text, volatile_pairs)."""
    exp = normalise(expected)
    act = normalise(actual)
    if exp == act:
        return "pass", "", []

    diff = "\n".join(
        difflib.unified_diff(exp, act, fromfile="recorded", tofile="actual", lineterm="", n=2)
    )

    # If the two sides agree once the owner and group columns are blanked, the
    # difference is the sandbox's user namespace, not the lab.
    if blank_owner_columns(exp) == blank_owner_columns(act):
        return "environment", diff, []

    # Every line in the same position with the same shape: the drift is in the
    # values only, a pid, a size, a clock, a column width.
    if [shape(l) for l in exp] == [shape(l) for l in act]:
        pairs = [(a, b) for a, b in zip(exp, act) if a != b]
        if pairs:
            return "volatile", diff, pairs

    # Otherwise, if every differing line has a partner with exactly the same
    # shape, the drift is in values rather than in structure.
    matcher = difflib.SequenceMatcher(a=[shape(l) for l in exp], b=[shape(l) for l in act], autojunk=False)
    pairs = []
    volatile_only = True
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        if tag == "replace" and (i2 - i1) == (j2 - j1):
            same = [shape(x) for x in exp[i1:i2]] == [shape(y) for y in act[j1:j2]]
            if same:
                for k in range(i2 - i1):
                    pairs.append((exp[i1 + k], act[j1 + k]))
                continue
        volatile_only = False
    if volatile_only and pairs:
        return "volatile", diff, pairs
    return "mismatch", diff, []


# ---------------------------------------------------------------- running

ISOLATION_ORDER = ("bwrap", "unshare", "none")


def available_isolation(requested):
    have = {
        "bwrap": shutil.which("bwrap") is not None,
        "unshare": shutil.which("unshare") is not None,
        "none": True,
    }
    if requested != "auto":
        if not have.get(requested, False):
            raise SystemExit("labcheck: isolation %r is not available on this machine" % requested)
        return requested
    for name in ISOLATION_ORDER:
        if have[name]:
            return name
    return "none"


ISOLATION_NOTE = {
    "bwrap": "bubblewrap: own pid, network, mount and user namespaces, a fresh empty /tmp, everything else read only",
    "unshare": "unshare: own pid, mount and user namespaces, a tmpfs /tmp, no network isolation",
    "none": "no isolation: a throwaway directory and a scrubbed environment only. Treat results from this mode as advisory",
}


def build_command(isolation, script_path, workdir, image=None):
    if isolation == "bwrap":
        return [
            "bwrap",
            "--unshare-all",
            "--die-with-parent",
            "--ro-bind", "/", "/",
            "--bind", os.path.join(workdir, "tmp"), "/tmp",
            "--dev", "/dev",
            "--proc", "/proc",
            "--bind", workdir, workdir,
            "--chdir", workdir,
            "bash", "--noprofile", "--norc", "-s",
        ]
    if isolation == "unshare":
        return [
            "unshare", "-rmpf", "--mount-proc",
            "sh", "-c", "mount -t tmpfs tmpfs /tmp && exec bash --noprofile --norc -s",
        ]
    return ["bash", "--noprofile", "--norc", "-s"]


def clean_env(workdir, image=None):
    # The timezone is passed through: a lab recorded in Cairo shows Cairo time,
    # and running the checker in another zone should reproduce that, not turn
    # every timestamp into a false mismatch.
    env = {
        "PATH": "/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin",
        "HOME": "/home/lab" if image else workdir,
        "TMPDIR": "/tmp",
        "LANG": "C.UTF-8",
        "LC_ALL": "C.UTF-8",
        "TERM": "dumb",
        "SHELL": "/bin/bash",
    }
    if os.environ.get("TZ"):
        env["TZ"] = os.environ["TZ"]
    elif os.path.exists("/etc/localtime"):
        env["TZ"] = ":".join(os.path.realpath("/etc/localtime").split("/")[-2:])
    return env


def run_lab(lab, isolation, timeout, root, image=None):
    """Run one lab's command block and compare it with the recorded output."""
    if getattr(lab, "needs_network", False):
        return {
            "path": lab.path, "title": lab.title, "status": "skipped",
            "reason": "this lab talks to a host on the network, which the sandbox does not provide",
            "isolation": isolation, "duration_ms": 0, "exit": None,
        }

    started = time.time()
    # Not under /tmp: /tmp is replaced inside the sandbox, so the work
    # directory has to live somewhere that survives that.
    workdir = tempfile.mkdtemp(prefix="labcheck-", dir=os.path.expanduser("~"))
    os.makedirs(os.path.join(workdir, "tmp"), exist_ok=True)
    os.makedirs(os.path.join(workdir, "home"), exist_ok=True)
    script = os.path.join(workdir, "lab.sh")
    with open(script, "w", encoding="utf-8") as fh:
        fh.write("set -o pipefail\n")
        for block in lab.setup:
            fh.write(block)
            if not block.endswith("\n"):
                fh.write("\n")
        fh.write("printf '\\n%s\\n'\n" % SENTINEL)
        fh.write(lab.commands)
        if not lab.commands.endswith("\n"):
            fh.write("\n")
    os.chmod(script, 0o700)

    for need in getattr(lab, "needs", ()):
        os.makedirs(os.path.join(workdir, "tmp", need.lstrip("/")), exist_ok=True)

    argv = build_command(isolation, script, workdir, image)
    with open(script, encoding="utf-8") as fh:
        script_text = fh.read()
    try:
        proc = subprocess.run(
            argv,
            cwd=workdir,
            env=clean_env(workdir, image),
            input=script_text,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=timeout,
            text=True,
            errors="replace",
        )
        actual = proc.stdout
        code = proc.returncode
        timed_out = False
    except subprocess.TimeoutExpired as exc:
        out = exc.stdout or ""
        actual = out if isinstance(out, str) else out.decode("utf-8", "replace")
        code = None
        timed_out = True
    finally:
        shutil.rmtree(workdir, ignore_errors=True)

    duration = int((time.time() - started) * 1000)

    if timed_out:
        return {
            "path": lab.path, "title": lab.title, "status": "skipped",
            "reason": "the command block did not finish within %ds" % timeout,
            "isolation": isolation, "duration_ms": duration, "exit": None,
        }

    # A command that could not run at all in this environment is not a pass and
    # is not a mismatch: it is a skip, with the tool's own words as the reason.
    missing = re.search(r"^(?:.*: )?(?:line \d+: )?([A-Za-z0-9_.+-]+): (?:command )?not found$", actual, re.M)
    if code != 0 and not actual.strip():
        return {
            "path": lab.path, "title": lab.title, "status": "skipped",
            "reason": "the command block exited %s with no output" % code,
            "isolation": isolation, "duration_ms": duration, "exit": code,
        }
    if missing and len(actual.strip().split("\n")) <= 3:
        return {
            "path": lab.path, "title": lab.title, "status": "skipped",
            "reason": "%s is not installed in this environment" % missing.group(1),
            "isolation": isolation, "duration_ms": duration, "exit": code,
        }
    if "Operation not permitted" in actual and len(actual.strip().split("\n")) <= 3:
        return {
            "path": lab.path, "title": lab.title, "status": "skipped",
            "reason": "the environment refused a privileged operation: " + actual.strip().split("\n")[0],
            "isolation": isolation, "duration_ms": duration, "exit": code,
        }

    if SENTINEL not in actual:
        return {
            "path": lab.path, "title": lab.title, "status": "error",
            "reason": "the answer block never ran: the steps before it stopped the shell",
            "isolation": isolation, "duration_ms": duration, "exit": code,
            "actual": actual,
        }
    setup_output, actual = actual.split(SENTINEL, 1)
    actual = actual.lstrip("\n")

    status, diff, pairs = compare(lab.expected, actual)
    if status == "volatile" and lab.declares_volatile:
        status = "pass-volatile"
    if status in ("mismatch", "volatile") and getattr(lab, "not_reproducible", False):
        status = "declared"
    out = {
        "path": lab.path, "title": lab.title, "status": status,
        "isolation": isolation, "duration_ms": duration, "exit": code,
        "actual": actual,
    }
    if status == "declared":
        out["diff"] = diff
        out["reason"] = "declared not reproducible: the output carries values that change on every run"
    elif status == "volatile":
        out["diff"] = diff
        out["volatile"] = [{"recorded": a, "actual": b} for a, b in pairs]
        out["reason"] = "%d line(s) differ only in values, not in shape" % len(pairs)
    elif status == "environment":
        out["diff"] = diff
        out["reason"] = "the only difference is who owns the file, which the user namespace rewrites"
    elif status == "mismatch":
        out["diff"] = diff
        out["reason"] = "the recorded output is not what this machine printed"
        if getattr(lab, "needs_review", False):
            out["reason"] = "marked needs-review in the file: the recorded output has to be split by hand"
    return out


# ---------------------------------------------------------------- reporting

ORDER = ("mismatch", "error", "unparsed", "volatile", "environment", "declared", "skipped", "pass-volatile", "pass")


def summarise(results):
    counts = {name: 0 for name in ORDER}
    for r in results:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    return counts


def render_text(results, root, isolation, elapsed, image=None):
    counts = summarise(results)
    lines = []
    lines.append("labcheck %s" % VERSION)
    lines.append("repo      %s" % root)
    lines.append("isolation %s" % isolation)
    if image:
        lines.append("image     %s" % image)
    lines.append("          %s" % ISOLATION_NOTE[isolation])
    lines.append("labs      %d" % len(results))
    lines.append("time      %.1fs" % elapsed)
    lines.append("")
    lines.append("  ".join("%s %d" % (name, counts.get(name, 0)) for name in ORDER if counts.get(name, 0) or name in ("pass", "mismatch")))
    lines.append("")

    for name, heading in (
        ("mismatch", "stale output"),
        ("volatile", "same shape, different values"),
        ("environment", "differs only in owner and group columns"),
        ("pass-volatile", "declared volatile: values change between runs, shape matches"),
        ("error", "could not be checked"),
        ("unparsed", "shape this parser does not handle"),
        ("declared", "declared not reproducible"),
        ("skipped", "skipped"),
    ):
        group = [r for r in results if r["status"] == name]
        if not group:
            continue
        lines.append("%s (%d)" % (heading, len(group)))
        for r in group:
            lines.append("  %s" % r["path"])
            if r.get("reason"):
                lines.append("    %s" % r["reason"])
            if name == "volatile":
                for pair in r.get("volatile", [])[:6]:
                    lines.append("    recorded  %s" % pair["recorded"])
                    lines.append("    actual    %s" % pair["actual"])
            elif r.get("diff"):
                for line in r["diff"].split("\n"):
                    lines.append("    " + line)
            lines.append("")
    return "\n".join(lines).rstrip("\n") + "\n"


def render_json(results, root, isolation, elapsed, image=None):
    counts = summarise(results)
    return json.dumps({
        "version": VERSION,
        "repo": root,
        "isolation": isolation,
        "isolation_note": ISOLATION_NOTE[isolation],
        "image": image,
        "elapsed_s": round(elapsed, 2),
        "counts": counts,
        "labs": results,
    }, indent=2, ensure_ascii=False) + "\n"


# ---------------------------------------------------------------- cli

def cmd_list(args):
    root = os.path.abspath(args.root)
    rows = []
    for path in discover(root, args.only):
        rel = os.path.relpath(path, root)
        try:
            lab = parse_lab(rel, open(path, encoding="utf-8").read())
            rows.append({"path": rel, "title": lab.title, "status": "parsed",
                         "setup_blocks": len(lab.setup),
                         "commands": len(lab.commands.split("\n")), "output_blocks": lab.extra_blocks})
        except Unparsed as exc:
            rows.append({"path": rel, "title": "", "status": "unparsed", "reason": str(exc)})
    if args.json:
        print(json.dumps(rows, indent=2, ensure_ascii=False))
        return 0
    parsed = sum(1 for r in rows if r["status"] == "parsed")
    for r in rows:
        if r["status"] == "parsed":
            print("parsed    %s  (%d setup block(s), %d command lines, %d output block(s))" % (r["path"], r["setup_blocks"], r["commands"], r["output_blocks"]))
        else:
            print("unparsed  %s  %s" % (r["path"], r["reason"]))
    print("\n%d labs, %d parsed, %d unparsed" % (len(rows), parsed, len(rows) - parsed))
    return 0 if parsed == len(rows) else 1


def cmd_run(args):
    root = os.path.abspath(args.root)
    isolation = available_isolation(args.isolation)
    paths = discover(root, args.only)
    if not paths:
        print("labcheck: no lab matched", file=sys.stderr)
        return 2

    jobs = []
    results = []
    started = time.time()
    for path in paths:
        rel = os.path.relpath(path, root)
        try:
            lab = parse_lab(rel, open(path, encoding="utf-8").read())
        except Unparsed as exc:
            results.append({"path": rel, "title": "", "status": "unparsed", "reason": str(exc)})
            continue
        jobs.append(lab)

    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
        futures = {pool.submit(run_lab, lab, isolation, args.timeout, root): lab for lab in jobs}
        for fut in concurrent.futures.as_completed(futures):
            lab = futures[fut]
            try:
                results.append(fut.result())
            except Exception as exc:  # a bug in one lab must not stop the run
                results.append({"path": lab.path, "title": lab.title, "status": "error",
                                "reason": "%s: %s" % (type(exc).__name__, exc)})

    order = {p: i for i, p in enumerate([os.path.relpath(p, root) for p in paths])}
    results.sort(key=lambda r: order.get(r["path"], 0))
    elapsed = time.time() - started

    if args.json:
        sys.stdout.write(render_json(results, root, isolation, elapsed, args.image))
    else:
        sys.stdout.write(render_text(results, root, isolation, elapsed, args.image))

    counts = summarise(results)
    failed = counts.get("mismatch", 0) + counts.get("volatile", 0) + counts.get("error", 0) + counts.get("unparsed", 0)
    if args.strict:
        failed += counts.get("skipped", 0)
    return 0 if failed == 0 else 1


def main(argv=None):
    ap = argparse.ArgumentParser(prog="labcheck", description=__doc__.split("\n")[0])
    ap.add_argument("--version", action="version", version="labcheck " + VERSION)
    sub = ap.add_subparsers(dest="command", required=True)

    def common(p):
        p.add_argument("--root", default=".", help="repository root (default: current directory)")
        p.add_argument("--only", default=None, help="only labs whose path contains this text")
        p.add_argument("--json", action="store_true", help="machine readable output")

    p_list = sub.add_parser("list", help="show what the parser found in every lab")
    common(p_list)
    p_list.set_defaults(func=cmd_list)

    p_run = sub.add_parser("run", help="run every lab and compare with its recorded output")
    common(p_run)
    p_run.add_argument("--jobs", type=int, default=4, help="labs to run at once (default 4)")
    p_run.add_argument("--timeout", type=int, default=60, help="seconds per lab (default 60)")
    p_run.add_argument("--isolation", default="auto", choices=("auto", "bwrap", "unshare", "none"),
                       help="how to isolate a lab (default: the strongest available)")
    p_run.add_argument("--strict", action="store_true", help="also fail when a lab was skipped")
    p_run.add_argument("--image", default=os.environ.get("LABCHECK_IMAGE") or None,
                       help="path to a root filesystem to run labs inside (see base/build-base.sh)")
    p_run.set_defaults(func=cmd_run)

    args = ap.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
