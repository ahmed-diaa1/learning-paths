#!/usr/bin/env python3
"""One-off: finish the 32 labs that are left after the re-record pass.

Two jobs, and both leave a visible mark in the file:

1. A lab with two output fences and a sentence between them keeps its shape.
   The new output is split at the line the second block used to start with, so
   the prose between the fences still introduces the same thing it did before.
   When that anchor cannot be found, the block is left exactly as it was and
   the lab is marked needs-review.

2. A lab whose output carries values that change on every run (a pid, a
   memory figure, a timing) is marked not-reproducible, and the checker then
   reports it as declared rather than as drift.
"""

import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("labcheck", os.path.join(HERE, "labcheck.py"))
labcheck = importlib.util.module_from_spec(spec)
spec.loader.exec_module(labcheck)

ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
IMAGE = "/home/sandbox/lp-base/root"

NOT_REPRO = {
    "en": "<!-- labcheck: not-reproducible -->",
    "ar": "<!-- labcheck: not-reproducible -->",
}
NEEDS_REVIEW = "<!-- labcheck: needs-review -->"


def details_fences(text):
    details = re.search(r"<details>(.*?)</details>", text, re.S)
    body = details.group(1)
    return [(details.start(1) + m.start(), details.start(1) + m.end(), m.group(1))
            for m in re.finditer(r"```[A-Za-z0-9_+-]*\n(.*?)```", body, re.S)]


def split_three(rel, apply):
    full = os.path.join(ROOT, rel)
    text = open(full, encoding="utf-8").read()
    lab = labcheck.parse_lab(rel, text)
    lab.setup = ["mkdir -p /tmp/lab"] + lab.setup
    res = labcheck.run_lab(lab, "bwrap", 60, ROOT, IMAGE)
    if res["status"] in ("skipped", "error"):
        return rel, "could not run: " + (res.get("reason") or "")

    actual = res.get("actual", "").rstrip("\n").split("\n")
    fences = details_fences(text)
    if len(fences) < 3:
        return rel, "not a two-output-block lab any more"

    second = [l for l in fences[2][2].strip("\n").split("\n") if l.strip()]
    anchor = second[0].strip() if second else ""
    cut = None
    for i, line in enumerate(actual):
        if anchor and line.strip() == anchor:
            cut = i
            break
    if cut is None:
        # Cannot tell where the reader's second block starts. Leave the file
        # alone and say so in the file.
        if apply and NEEDS_REVIEW not in text:
            m = re.search(r"<summary>.*?</summary>\n", text, re.S)
            text = text[:m.end()] + "\n" + NEEDS_REVIEW + "\n" + text[m.end():]
            open(full, "w", encoding="utf-8").write(text)
        return rel, "no anchor for the second block, marked needs-review"

    first_new = "\n".join(actual[:cut])
    second_new = "\n".join(actual[cut:])
    if apply:
        new = text
        shift = 0
        for (start, end, _), chunk in zip(fences[1:3], (first_new, second_new)):
            block = "```\n" + chunk + "\n```"
            new = new[:start + shift] + block + new[end + shift:]
            shift += len(block) - (end - start)
        open(full, "w", encoding="utf-8").write(new)
    return rel, "split at the second block's first line"


def mark_not_reproducible(rel, apply):
    full = os.path.join(ROOT, rel)
    text = open(full, encoding="utf-8").read()
    if NOT_REPRO["en"] in text:
        return rel, "already marked"
    if apply:
        m = re.search(r"<summary>.*?</summary>\n", text, re.S)
        if not m:
            return rel, "no summary line"
        text = text[:m.end()] + "\n" + NOT_REPRO["en"] + "\n" + text[m.end():]
        open(full, "w", encoding="utf-8").write(text)
    return rel, "marked not reproducible"


def main():
    apply = "--apply" in sys.argv
    three = [l.strip() for l in open("/tmp/three.txt") if l.strip()]
    other = [l.strip() for l in open("/tmp/other.txt") if l.strip()]

    for rel in three:
        r, why = split_three(rel, apply)
        print("split  %-58s %s" % (r, why))
    for rel in other:
        r, why = mark_not_reproducible(rel, apply)
        print("mark   %-58s %s" % (r, why))


if __name__ == "__main__":
    main()
