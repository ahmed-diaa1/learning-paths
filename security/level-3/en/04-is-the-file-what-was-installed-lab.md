# Chapter 4 lab: the check that compares files to what was installed

Chapter: [04-is-the-file-what-was-installed.md](04-is-the-file-what-was-installed.md)  

The lab for chapter 4 alone  
Expected time is fifteen minutes  

## What you will do

Ask the package manager to check one package against the fingerprints it recorded, read the list of files it owns, then read the file it compares against  

## What you need

Debian or Ubuntu with `dpkg`, `ls`, `grep`  
Nothing that needs root  

## Steps

1 Run the check

```
dpkg -V coreutils; echo "exit=$?"
```

2 Read the files the package owns

```
dpkg -L coreutils | head -3
```

3 Read the fingerprint file

```
ls -l /var/lib/dpkg/info/coreutils.md5sums
grep -c . /var/lib/dpkg/info/coreutils.md5sums
```

## What success looks like

Step 1 prints nothing when every file matches, and one line per file that does not, starting with a word such as `missing`  
Step 2 prints paths, the first of which is `/`  
Step 3 prints the fingerprint file and the number of lines in it, 220 on the machine I ran this on  

On this machine the check reported three missing documentation files and still exited `0`, which is the pair of facts the chapter wants you to hold together: a difference was found, and the exit code did not say so  
If your step 1 prints nothing at all, your package is untouched as far as these fingerprints go, and that is not the same as safe  

## Mark yourself

<details>
<summary>Answer</summary>

```
dpkg -V coreutils; echo "exit=$?"
dpkg -L coreutils | head -3
ls -l /var/lib/dpkg/info/coreutils.md5sums; grep -c . /var/lib/dpkg/info/coreutils.md5sums
```

Real output from the machine I ran it on

```
missing     /usr/share/doc/coreutils/AUTHORS
missing     /usr/share/doc/coreutils/NEWS.Debian.gz
missing     /usr/share/doc/coreutils/NEWS.gz
exit=0
/.
/bin
/bin/cat
/var/lib/dpkg/info/coreutils.md5sums
220
```

What it proves: the check compares today's files to a list written at install time, it names differences rather than danger, and its exit code does not carry the difference  
What differs on your machine: which files it reports, and whether it reports any  

</details>
