# 1 A baseline: fingerprints you compare later

Chapter lab: [01-baseline-lab.md](01-baseline-lab.md)  

The third level took a fingerprint of one file. Here you build a baseline for every file in a directory and compare later with one command.  

The difference is that the comparison prints a line per changed file instead of you opening files and comparing by hand.  

## The two commands

`sha256sum` computes fingerprints and saves them to a file, and `sha256sum -c` reads that file and compares each line against the file on disk.  

## The lab

### Step 1: build a baseline

```
printf 'one\n' > a.txt
printf 'two\n' > b.txt
sha256sum a.txt b.txt > baseline.sha
cat baseline.sha
```

Real output:  

```
2c8b08da5ce60398e1f19af0e5dccc744df274b826abe585eaba68c525434806  a.txt
27dd8ed44a83ff94d557f9fd0412ed5a8cbca69ea04922d88c01184a07300a5a  b.txt
```

What this proves: one file holds the fingerprint of every file, and the two spaces between fingerprint and name are part of the known format.  

### Step 2: change a file and compare

```
printf 'one changed\n' > a.txt
sha256sum -c baseline.sha
```

Real output:  

```
a.txt: FAILED
b.txt: OK
sha256sum: WARNING: 1 computed checksum did NOT match
```

What this proves: the command names the file that changed and the one that did not, and the warning at the end sums up the result.  

And it returns a non-zero exit code, so you can put it in a script and let it stop on its own.  

### Step 3: know the limits

The `baseline.sha` file itself has to be protected, because whoever changed the file can change the fingerprint too.  

What this proves: a baseline must live elsewhere, or on another machine, otherwise it is just a number on the same box.  

### Step 4: know when the method works

It works on configuration files that do not change often, such as `/etc` and service files. It does not work on files that change every minute like logs, because every comparison would print thousands of differences.  

What this proves: choosing the files is part of the method, and whoever puts everything in the list gets noise and misses what they were looking for.  

## Wrong ideas

A baseline prevents changes. It detects them, and preventing is something else.  

A file not in the list means the machine is clean. It means the files in the list did not change, and other files were never in the list.  

## What will differ on your machine

The file names and the fingerprints. What stays is the method: take a baseline, keep it elsewhere, compare later.  

## Something that makes a difference

Build a baseline of the files that matter today. Tomorrow you will need it and you cannot build it retroactively.  
