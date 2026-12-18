#!/usr/bin/env python3
"""Re-record the output fence of labs that labcheck marks as stale.

This is a migration script, not part of labcheck. labcheck itself has no write
mode on purpose. This script is the one thing allowed to edit a chapter, and it
edits exactly one region: the recorded output fence inside <details>.

It refuses to touch a lab when:
- the lab has more than one output fence (a human decides how to split it)
- the lab does not parse
- the new output is empty

Usage:
    python3 record_labs.py --image /path/to/rootfs --list paths.txt [--apply]

Without --apply it prints what it would change.
"""

import argparse
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), ".."))

import importlib.util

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
    if len(fences) != 2:
        return None
    start = details.start(1) + fences[1].start()
    end = details.start(1) + fences[1].end()
    return start, end


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.abspath(os.path.join(HERE, "..", "..")))
    ap.add_argument("--image", required=True)
    ap.add_argument("--list", required=True, help="file with one repo relative lab path per line")
    ap.add_argument("--kind", choices=("machine", "state"), default="machine")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--timeout", type=int, default=60)
    args = ap.parse_args()

    paths = [line.strip() for line in open(args.list, encoding="utf-8") if line.strip()]
    changed, skipped = [], []

    for rel in paths:
        full = os.path.join(args.root, rel)
        text = open(full, encoding="utf-8").read()
        span = fence_span(text)
        if span is None:
            skipped.append((rel, "not exactly one output fence, a person decides how to split it"))
            continue
        try:
            lab = labcheck.parse_lab(rel, text)
        except labcheck.Unparsed as exc:
            skipped.append((rel, "does not parse: %s" % exc))
            continue

        result = labcheck.run_lab(lab, "bwrap", args.timeout, args.root, args.image)
        if result["status"] == "pass":
            skipped.append((rel, "already matches, nothing to record"))
            continue
        if result["status"] in ("skipped", "error"):
            skipped.append((rel, "could not be run: %s" % result.get("reason")))
            continue
        actual = result.get("actual", "").rstrip("\n")
        if not actual.strip():
            skipped.append((rel, "the run produced no output"))
            continue

        lang = "ar" if "/ar/" in rel else "en"
        note = DEPENDS_ON_MACHINE[lang] if args.kind == "machine" else DEPENDS_ON_STATE[lang]

        start, end = span
        new_block = "```\n%s\n```" % actual
        head = text[:start]
        # Put the dependency line just above the output fence, unless it is
        # already there.
        if note not in head[-400:]:
            head = head.rstrip("\n") + "\n\n" + note + "\n\n"
        new_text = head + new_block + text[end:]

        changed.append(rel)
        if args.apply:
            open(full, "w", encoding="utf-8").write(new_text)

    print("changed: %d" % len(changed))
    for rel in changed:
        print("  " + rel)
    print("skipped: %d" % len(skipped))
    for rel, why in skipped:
        print("  %s: %s" % (rel, why))
    return 0 if not skipped else 1


if __name__ == "__main__":
    sys.exit(main())
