# 10 A final check with one file that changed

Chapter lab: [10-audit-lab.md](10-audit-lab.md)  

## The situation

The last step of a review is confirming the files on disk are the ones installed  
And the question is which single tool compares everything  

## The command and its output

```
dpkg -V coreutils > /tmp/vv.txt 2>&1; echo "exit=$?"; wc -l < /tmp/vv.txt
```

Real output  

```
exit=0
248
```

## What it proves and what it does not

What it proves  
The command exited zero  
And the output holds 248 lines  

What it does not prove  
It does not prove the package is clean  
248 lines mean differences were found  

A zero exit alongside output means the differences are not the kind that changes code  
Every line in that file names missing documentation, not executables  

## What breaks it

The exit code alone lies  
If you put the command into a pipe with another tool  
the number you see belongs to the other tool, not to this command  

And the second case  
On a half installed package verification returns many differences  
and not all of them mean a harmful change  

## Exercise

Run verification on a package you hold  
Read the code and the output  
And say whether the differences are serious  

<details>
<summary>Answer</summary>

```
dpkg -V coreutils > /tmp/vv.txt 2>&1; echo "exit=$?"; head -3 /tmp/vv.txt
```

Real output  

```
exit=0
missing     /usr/share/doc/coreutils/AUTHORS
missing     /usr/share/doc/coreutils/NEWS.Debian.gz
missing     /usr/share/doc/coreutils/NEWS.gz
```

The code is zero  
And every line names missing documentation  
Not one line says an executable changed  

So these differences are not a security problem  
But they do say the package is not a complete copy of what was installed  
And that is what goes in the review report  

</details>
