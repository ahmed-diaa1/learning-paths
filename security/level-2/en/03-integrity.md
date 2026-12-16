# 3 A file that changed and nobody knows when

Chapter lab: [03-integrity-lab.md](03-integrity-lab.md)  

## The situation

A review asks whether the executables are the ones installed  
And the question is which single tool compares every file against its fingerprint  

## The command and its output

```
dpkg -V coreutils > /tmp/v.txt 2>&1; echo exit=$?; wc -l < /tmp/v.txt; ls -l /var/lib/dpkg/info/coreutils.md5sums
```

Real output  

```
exit=0
248
-rw-r--r-- 1 root root 12298 Aug 25 18:12 /var/lib/dpkg/info/coreutils.md5sums
```

## What it proves and what it does not

What it proves  
The command exited zero  
Its output holds 248 lines  
And the reference fingerprint file exists and is readable  

What it does not prove  
It does not prove the package is clean  
248 lines mean differences were found  

Every line names missing documentation  
Not one line says an executable changed  

## What breaks it

The exit code alone lies  
Put the command into a pipe with another tool  
and the number you see belongs to that other tool  

And the second case where it lies  
On a half installed package you will see many differences  
and not all of them mean a harmful change  

## Exercise

Run verification on a package you hold  
Read the code and the first three lines  
And say whether the differences are serious  

<details>
<summary>Answer</summary>

```
dpkg -V coreutils > /tmp/v.txt 2>&1; echo exit=$?; head -3 /tmp/v.txt
```

Real output  

```
exit=0
missing     /usr/share/doc/coreutils/AUTHORS
missing     /usr/share/doc/coreutils/NEWS.Debian.gz
missing     /usr/share/doc/coreutils/NEWS.gz
```

The code is zero and every line is missing documentation  
So no executable changed  

The verdict for the report is that the package is not a complete copy of what was installed  
But there is no evidence of a harmful change  

</details>
