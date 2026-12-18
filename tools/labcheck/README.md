# labcheck

Every lab in this repository ends with a block that says what the commands
printed on the machine they were run on. That block is a promise: this is real
output, not a description of it. Nothing enforced that promise until now, and a
chapter can drift from what a current machine actually prints without anyone
noticing.

labcheck reads a lab, replays its steps and its answer block in a throwaway
environment, and compares what comes back with what the lab recorded. A
difference is printed as a diff, with both sides.

It never edits a chapter. There is no write mode, on purpose: a checker that
can fix the thing it checks cannot be trusted to report on it.

## Running it

```
python3 tools/labcheck/labcheck.py list
python3 tools/labcheck/labcheck.py run
```

`list` shows what the parser found in each lab and fails when a lab has a shape
it cannot read. `run` executes them and compares.

Useful flags:

```
--only linux/level-1      only labs whose path contains this text
--jobs 6                  labs at once (default 4)
--timeout 60              seconds per lab (default 60)
--json                    machine readable output
--strict                  also fail when a lab was skipped
--isolation auto|bwrap|unshare|none
```

Exit codes: 0 when every lab matches, 1 when anything mismatched or was
volatile, 2 when the tool itself could not run. Skipped labs do not fail the
run unless `--strict` is given, because they are reported by name either way.

## What a run looks like today

This is a real run on the machine this tool was written on, Ubuntu 22.04:

```
labcheck 0.1.0
repo      /path/to/learning-paths
isolation bwrap
          bubblewrap: own pid, network, mount and user namespace, tmpfs /tmp, rest of the disk read only
labs      198
time      33.3s

mismatch 154  volatile 29  environment 2  pass 13
```

That number is the point of the tool. 198 labs were recorded on one machine;
154 of them print something different on another machine, a year later. Some of
those differences are the lab drifting, some are the environment, and the tool
does not pretend to know which: it prints the diff and lets a person decide.

## How a lab is read

Every lab file has the same shape: a `## Steps` section with fenced command
blocks, then a `<details>` block whose first fence is the answer command block
and whose remaining fences are the recorded output.

The steps are part of the lab, because the answer block assumes the directories
and files the steps created. So the checker runs the steps and the answer block
in one shell, in order, and compares only the output after the answer block
starts. That boundary is marked with a line the tool prints itself.

A lab whose shape does not fit is reported as unparsed with the reason. It is
never guessed at and never silently skipped.

## How the comparison works

1. Trailing whitespace and trailing blank lines are dropped from both sides.
   Nothing else is dropped: leading spaces are the alignment in a `ps` or `ls`
   table, and a table that loses its alignment has drifted.
2. If the two sides are equal, the lab passes.
3. If they are equal once the owner and group columns of `ls -l` lines are
   blanked, the result is `environment`: a user namespace rewrites who owns a
   file, and that is the sandbox, not the lab.
4. If every line has the same shape after numbers and hex are blanked, the
   result is `volatile`: a pid, a size or a clock changed. The report shows the
   recorded line and the actual line side by side. It is not a pass.
5. Anything else is a `mismatch`, with a unified diff.

## Where it runs

A lab runs in a fresh environment, strongest first:

- `bwrap`: own pid, network, mount and user namespaces, a fresh empty `/tmp`
  on the same filesystem so `df` still reports real numbers, everything else
  read only.
- `unshare -rmpf`: own pid, mount and user namespaces with a tmpfs `/tmp`, no
  network isolation.
- none: a throwaway directory and a scrubbed environment. The report says so on
  every run, because results from that mode are advisory.

The environment is scrubbed to `PATH`, `HOME`, `TMPDIR`, `LANG`, `LC_ALL`,
`TERM`, `SHELL` and the machine's timezone. The timezone is passed through on
purpose: a lab recorded in Cairo shows Cairo time, and a checker running
elsewhere should reproduce that rather than turn every timestamp into a false
mismatch.

## What it cannot tell you

- Whether a difference is drift or a different machine. It shows the diff.
- Anything about a lab whose commands need root, a package that is not
  installed, or a service that is not running. Those come back as a mismatch or
  a skip with the tool's own error text, and a person has to read them.
- Whether the recorded output was ever real. It can only say whether it is
  reproducible now.

## Tests

```
python3 tools/labcheck/tests/test_labcheck.py
```

The parsing tests run against the real labs in this repository, because the
shape that has to keep working is the shape those files actually have. The
broken shapes are written inline: a lab with no details block, a details block
with one fence, an empty command block, two details blocks.

## Continuous integration

`ci.yml` is the GitHub Actions workflow. It is not at `.github/workflows/`
because the token used to publish this repository cannot create workflow files;
GitHub rejects the whole push when one is included. Move it in with:

```
mkdir -p .github/workflows && git mv tools/labcheck/ci.yml .github/workflows/labcheck.yml
```

The workflow runs the unit tests, then a full `labcheck run` whose report is
uploaded as an artifact, and fails only when a lab cannot be parsed. It does
not fail on mismatches yet: there are 154 of them, and a check that is red from
the first day is a check people learn to ignore. Fix the recorded output first,
then tighten the gate.
