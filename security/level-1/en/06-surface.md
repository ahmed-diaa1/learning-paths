# 6 Files that run with more privilege than you hold

Chapter lab: [06-surface-lab.md](06-surface-lab.md)  

## The situation

A review hunts the roads that reach root  
And the first question is the files that run with their owner's privilege  

## The command and its output

```
find / -xdev -perm -4000 -type f 2>/dev/null | wc -l
```

Real output  

```
17
```

## What it proves and what it does not

What it proves  
Seventeen executables carry the high privilege bit  
And the search stayed on one filesystem because of `-xdev`  

What it does not prove  
It does not prove any of them holds a flaw  
And it does not prove this is the real count across every disk  

A file with that bit runs with its owner's privilege  
And if its owner is root then that file runs as root  

## What breaks it

This search lies in one case  
If other filesystems are mounted on the machine  
`-xdev` stops the walk and the count comes out lower than reality  

And the second case  
Files carrying a partial capability instead of the full bit  
do not appear in this search at all  

## Exercise

Count the files with the full bit  
Then count those not owned by root  
And say which figure is the one to worry about  

<details>
<summary>Answer</summary>

```
find / -xdev -perm -4000 -type f 2>/dev/null | wc -l
find / -xdev -perm -4000 ! -user root -type f 2>/dev/null | wc -l
```

Real output  

```
17
0
```

Seventeen files with the full bit, all owned by root  
And the figure to worry about is the second one if it were not zero  
Because a file that runs with its owner's privilege while its owner is not root means an ordinary user controls code running with higher privilege  

</details>
