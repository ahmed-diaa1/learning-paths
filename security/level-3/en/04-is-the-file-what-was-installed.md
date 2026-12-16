# 4 Is the file on disk what was installed

Chapter lab: [04-is-the-file-what-was-installed-lab.md](04-is-the-file-what-was-installed-lab.md)  

The executable you use every day can change  
And the question a review asks is whether it still matches what came from the package  

The tool that judges this is the package manager itself  

## The exercise

### Step 1: Find out which package owns the file

```
dpkg -S /bin/sleep
```

Real output  

```
coreutils: /bin/sleep
```

The file belongs to the `coreutils` package  

What this proves  
A record ties every file to the package that delivered it  
And that record is the basis of any check  

### Step 2: Try the path you would expect

```
dpkg -S /usr/bin/sleep
```

Real output  

```
dpkg-query: no path found matching pattern /usr/bin/sleep
```

That path is not in the record  
Even though the `sleep` binary works normally  

What this proves  
Modern systems merge `/bin` and `/usr/bin`  
And the record keeps the original path, not the one you see  

### Step 3: Verify the whole package

```
dpkg -V coreutils
```

`-V` compares every file in the package against the fingerprint recorded at install time  

Real output, trimmed  

```
missing     /usr/share/doc/coreutils/AUTHORS
missing     /usr/share/doc/coreutils/NEWS.Debian.gz
missing     /usr/share/doc/coreutils/NEWS.gz
```

And the total line count  

```
248
```

248 lines, all of them missing documentation files  
Not one line says an executable changed  

What this proves  
Verification separates a missing file from a changed one  
And what is missing here is not a security risk  

### Step 4: Read the exit code

```
dpkg -V coreutils > /tmp/v.txt 2>&1; echo "exit=$?"
```

Real output  

```
exit=0
```

Exit code zero with 248 lines of output  

What this proves  
The exit code is not proof there are no differences  
And whoever builds a check must read the output, not only the code  

### Step 5: Fall into the trap

Had I written the command like this  

```
dpkg -V coreutils | head -5; echo "exit=$?"
```

That number would be `head`'s exit code, not `dpkg`'s  

What this proves  
A quick check can hand you a comforting number that belongs to another command  
And that mistake repeats in a lot of scripts  

### Step 6: Read the file's fingerprint yourself

```
md5sum /bin/sleep
```

Real output  

```
ba6bb18edc7e7bba9e6bc5a1a8551134  /bin/sleep
```

You can compare that against the fingerprint in the package  
And if they differ the file changed  

What this proves  
Verification is not magic  
It is one fingerprint compared with another  

### Step 7: See the package version

```
dpkg -l coreutils | tail -2
```

Real output  

```
ii  coreutils      8.32-4.1ubuntu1.4 amd64        GNU core utilities
```

State `ii` means installed and configured  
And the number is the version on the machine  

What this proves  
A review starts from the version  
Because a known flaw belongs to a specific version  

## What changes on your machine

On a distribution using `rpm` the command is `rpm -V`  
On macOS there is no central package manager of the same shape  
And the missing files on your machine differ by what documentation was stripped  
