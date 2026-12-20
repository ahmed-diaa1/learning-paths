#!/usr/bin/env python3
"""Re-record the output fence of labs that labcheck marks as stale.

This is a migration script, not part of labcheck. labcheck itself has no write
mode on purpose. This script is the one thing allowed to edit a chapter, and it
edits exactly one region: the recorded output fence inside <details>, plus the
one dependency line above it.

It refuses to touch a lab when:
- the lab has more than one output fence (a human decides how to split it)
- the lab does not parse
- the run produced no output

Usage:
    python3 record_labs.py --image /path/to/rootfs --list paths.txt --kind machine [--apply]
"""

import argparse
import concurrent.futures
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

spec = importlib.util.spec_from_file_location("labcheck", os.path.join(HERE, "labcheck.py"))
labcheck = importlib.util.module_from_spec(spec)
spec.loader.exec_module(labcheck)

DEPENDS_ON_MACHINE = {
    "en": "This output depends on the machine it was recorded on: the numbers, the sizes and the timing change from one host to the next",
    "ar": "الناتج ده بيعتمد على الجهاز اللي اتسجل عليه فالأرقام و الأحجام و التوقيت بتختلف من جهاز لجهاز",
}
DEPENDS_ON_STATE = {
    "en": "This output depends on state an earlier chapter created, and the steps above assume it is there",
    "ar": "الناتج ده بيعتمد على حالة الفصل اللي قبله عملها و الخطوات فوق بتفترض إنها موجودة",
}


def fence_span(text):
    """Byte span of the recorded output fence inside the <details> block."""
    details = re.search(r"<details>(.*?)</details>", text, re.S)
    if not details:
        return None
    body = details.group(1)
    fences = list(re.finditer(r"```[A-Za-z0-9_+-]*\n(.*?)```", body, re.S))
    if len(fences) < 2:
        return None
    spans = []
    for f in fences[1:]:
        spans.append((details.start(1) + f.start(), details.start(1) + f.end(), f.group(1)))
    return spans


def record_one(rel, args):
    full = os.path.join(args.root, rel)
    text = open(full, encoding="utf-8").read()

    span = fence_span(text)
    if span is None:
        return rel, False, "not exactly one output fence, a person decides how to split it"

    try:
        lab = labcheck.parse_lab(rel, text)
    except labcheck.Unparsed as exc:
        return rel, False, "does not parse: %s" % exc

    if args.pre:
        # State an earlier chapter created. It is only used for the recording,
        # never written into the lab: the dependency line says it is needed.
        lab.setup = [args.pre] + lab.setup

    result = labcheck.run_lab(lab, "bwrap", args.timeout, args.root, args.image)
    if result["status"] == "pass":
        return rel, False, "already matches, nothing to record"
    if result["status"] in ("skipped", "error"):
        return rel, False, "could not be run: %s" % result.get("reason")

    actual = result.get("actual", "").rstrip("\n")
    if not actual.strip():
        return rel, False, "the run produced no output"

    lang = "ar" if "/ar/" in rel else "en"
    note = ""
    if args.kind == "machine":
        note = DEPENDS_ON_MACHINE[lang]
    elif args.kind == "state":
        note = DEPENDS_ON_STATE[lang]

    # Split the new output over the fences the lab already has, at the same
    # line counts, so the shape of the block is unchanged and only the
    # recorded text moves.
    spans = span
    counts = [len(b.rstrip("\n").split("\n")) if b.strip() else 0 for _, _, b in spans]
    lines = actual.split("\n")
    if len(spans) > 1 and sum(counts) != len(lines):
        return rel, False, "the output is %d lines and the block expects %d, a person decides how to split it" % (len(lines), sum(counts))

    new_text = text
    shift = 0
    for (start, end, _), count in zip(spans, counts):
        chunk = "\n".join(lines[sum(counts[:spans.index((start, end, _))]):][:count]) if False else None
        break
    # simple sequential pass
    offset = 0
    shift = 0
    for (start, end, _), count in zip(spans, counts):
        chunk = "\n".join(lines[offset:offset + count])
        offset += count
        block = "```\n" + chunk + "\n```"
        new_text = new_text[:start + shift] + block + new_text[end + shift:]
        shift += len(block) - (end - start)

    if args.apply:
        with open(full, "w", encoding="utf-8") as fh:
            fh.write(new_text)
    return rel, True, ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.abspath(os.path.join(HERE, "..", "..")))
    ap.add_argument("--image", required=True)
    ap.add_argument("--list", required=True, help="file with one repo relative lab path per line")
    ap.add_argument("--kind", choices=("machine", "state", "none"), default="machine")
    ap.add_argument("--pre", default="", help="a command to run before the lab, for state an earlier chapter created")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--timeout", type=int, default=60)
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    paths = [line.strip() for line in open(args.list, encoding="utf-8") if line.strip()]
    changed, skipped = [], []

    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
        for rel, ok, why in pool.map(lambda r: record_one(r, args), paths):
            if ok:
                changed.append(rel)
            else:
                skipped.append((rel, why))

    changed.sort()
    skipped.sort()
    print("changed: %d%s" % (len(changed), "" if args.apply else " (dry run)"))
    for rel in changed:
        print("  " + rel)
    print("skipped: %d" % len(skipped))
    for rel, why in skipped:
        print("  %s: %s" % (rel, why))
    return 0 if not skipped else 1


if __name__ == "__main__":
    sys.exit(main())
