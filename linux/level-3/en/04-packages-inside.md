# 4 Packages from the inside: who changed a system file

Chapter lab: [04-packages-inside-lab.md](04-packages-inside-lab.md)  

An administrator installs packages and removes them, and the question after any incident is whether a system file was changed after installation.  

The answer lives in the package manager's database, because it stores a fingerprint for every file in a package.  

## The tool

`dpkg --verify` compares installed files against the fingerprints in the database and prints a line for anything changed.  

And one limit matters: it compares against fingerprints taken at install time, so someone who changed the file and the fingerprint together leaves nothing to find.  

## The lab

### Step 1: run the check

```
dpkg --verify 2>&1 | head -3
```

Real output:  

```
missing     /usr/share/doc/libgme0/changelog.Debian.gz
missing     /usr/share/doc/libnet-ssleay-perl/CONTRIBUTING.md
missing     /usr/share/doc/libnet-ssleay-perl/Credits
```

The word `missing` means the file is not there, and the tool reported no file as changed.  

What this proves: a missing documentation file is not a security incident, and the line that matters is one saying a file exists and was modified.  

What will differ on your machine: the list, and a machine with many packages gives more lines.  

### Step 2: know the check needs privilege

```
apt-get check 2>&1 | tail -2
```

Real output:  

```
E: Could not open lock file /var/lib/dpkg/lock-frontend - open (13: Permission denied)
E: Unable to acquire the dpkg frontend lock (/var/lib/dpkg/lock-frontend), are you root?
```

What this proves: a full package check runs with administrative rights, and running it as an ordinary user gives an incomplete result or an error.  

That explains why hand-written audit scripts report something reassuring when they checked nothing at all.  

### Step 3: ask which package owns a file

```
dpkg -S /usr/bin/ls 2>&1 | head -2
```

Real output:  

```
dpkg-query: no path found matching pattern /usr/bin/ls
```

What this proves: that file is not recorded in the database on my machine, because the image I run on was built a different way.  

On your machine you get a line saying the file belongs to `coreutils`.  

And the lesson from the failure: a tool that finds nothing is not telling you there is no problem, it is telling you it does not know.  

## Wrong ideas

`dpkg --verify` finds any modification. It finds modifications that change the fingerprint recorded at install, and someone who changes both leaves nothing to find.  

No output means the machine is clean. No output means it found no difference in the files it could read, and files it could not read are not in the count.  

## What will differ on your machine

The lists and the packages. What stays is reading the kind of line, not the number of lines.  

## Something that makes a difference

A package check is not a replacement for fingerprints you store off the machine. It protects you from a casual edit, and the stored fingerprints protect you from someone who knows what they are doing.  
