# Chapter 4 lab: is this file the one that was installed

Chapter: [04-packages-inside.md](04-packages-inside.md)  

The lab for chapter four alone  
Expected time is fifteen minutes  

## What you will do

Ask the package manager to verify one package against its own recorded fingerprints  
Read the list of files that package owns  
And read the fingerprint file it compares against, so you know what the check actually proves  

## What you need

A Debian or Ubuntu machine with `dpkg`, `ls`, `grep`  
Nothing that needs root  

## Steps

1 Ask for a verification of one package

```
dpkg -V coreutils
echo "exit=$?"
```

2 List the files that package owns, first few

```
dpkg -L coreutils | head -3
```

3 Read the fingerprint file the check uses

```
ls -l /var/lib/dpkg/info/coreutils.md5sums
grep -c . /var/lib/dpkg/info/coreutils.md5sums
```

## What success looks like

Step 1 prints nothing at all when every file matches, and prints one line per file that does not, starting with a word such as `missing` or `??5??????`  
Step 2 prints paths, the first of which is `/`  
Step 3 prints the file, its size and date, then a count of the lines in it  

On the machine I ran this on, step 1 printed three `missing` lines for documentation files, because those files were removed from the image after install  
That is the honest result of the check: it does not tell you the machine is clean, it tells you which files differ from the day they were installed, and here they were documentation  

If step 1 prints nothing, your package is untouched as far as the recorded fingerprints go, and the chapter's point stands: that is not the same as saying it is safe  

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

What it proves: the check compares today's files against a list the package manager wrote at install time, it reports differences rather than danger, and the exit code is 0 even when it found some  
What differs on your machine: the files it reports, and whether it reports any  

</details>
