# Chapter 1 lab: the machine tells you how open it is

Chapter: [01-read-the-hardening.md](01-read-the-hardening.md)  

The lab for chapter 1 alone  
Expected time is fifteen minutes  

## What you will do

Read four hardening values straight off the machine: two kernel settings, the mask that decides what a new file starts as, and the directories anyone can write into  

## What you need

Linux with `sysctl`, `umask`, `find`  
Nothing that needs root  

## Steps

1 Two kernel settings

```
sysctl kernel.randomize_va_space
sysctl kernel.kptr_restrict
```

2 The mask on new files

```
umask
```

3 Directories anyone can write into

```
find / -xdev -type d -perm -0002 2>/dev/null | head -4
```

## What success looks like

Step 1 prints two values, `2` and `0` on the machine I ran this on  
Step 2 prints a four digit mask, `0022` here  
Step 3 prints the directories, `/tmp`, `/var/tmp`, `/var/crash` and `/run` here  

Read them as statements: address randomisation is on at level two, kernel pointer restriction is off, new files are world readable and not writable, and four directories are writable by anyone  
Those four directories are the ones the machine needs to work, so the finding is not the list, it is whether anything you care about sits inside them  
If `kernel.kptr_restrict` were `1` or `2`, the kernel would hide addresses from unprivileged readers, which is one fewer hint for anyone attacking it  

## Mark yourself

<details>
<summary>Answer</summary>

```
sysctl kernel.randomize_va_space
sysctl kernel.kptr_restrict
umask
find / -xdev -type d -perm -0002 2>/dev/null | head -4
```

Real output from the machine I ran it on

```
kernel.randomize_va_space = 2
kernel.kptr_restrict = 0
0022
/var/tmp
/var/crash
/run
/home/sandbox/lp-base/root/tmp
```

What it proves: hardening is a set of values you can read in one pass, each value is either what you want or a decision you now know about  
What differs on your machine: the values, and whether those four directories are the same four  

</details>
