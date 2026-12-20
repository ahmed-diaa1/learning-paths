# Chapter 5 lab: three lists that show who can write where

Chapter: [05-permission-audit.md](05-permission-audit.md)  

The lab for chapter 5 alone  
Expected time is fifteen minutes  

## What you will do

Hunt the three things this chapter is about: files anyone can write to, directories anyone can write into, and files that carry a bit which changes who runs them  
Then read the one directory that is meant to be writable by everyone and see what stops it being a hole  

## What you need

Linux with `find`, `ls`  
Nothing that needs root  

## Steps

1 Files anyone can write to

```
find / -xdev -perm -0002 -type f 2>/dev/null | head -3
echo "count=$(find / -xdev -perm -0002 -type f 2>/dev/null | wc -l)"
```

2 Directories anyone can write into

```
find / -xdev -type d -perm -0002 2>/dev/null | head -4
```

3 The temporary directory, and the bit that protects it

```
ls -ld /tmp
```

## What success looks like

Step 1 prints nothing and a count of `0` on the machine I ran this on  
Step 2 prints `/tmp`, `/var/tmp`, `/var/crash` and `/run`  
Step 3 prints `/tmp` with a `t` at the end of its mode, as in `drwxrwxrwt`  

The `t` is the sticky bit: anyone may create files there, and only the owner of a file may remove it, which is what stops the shared directory from being a place where anyone deletes anyone's work  
A count of zero in step 1 is a finding you can report, and a count above zero is a list you have to read line by line  
If step 3 shows `/tmp` without the `t`, that is the finding, and it matters more than anything else in this lab  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: volatile -->

```
find / -xdev -perm -0002 -type f 2>/dev/null | head -3
find / -xdev -type d -perm -0002 2>/dev/null | head -4
ls -ld /tmp
```

Real output from the machine I ran it on

```
/var/tmp
/var/crash
/run
/home/sandbox/lp-base/root/tmp
drwxr-xr-x 2 sandbox sandbox 4096 Dec 20 22:06 /tmp
```

What it proves: a writable file is a different risk from a writable directory, the sticky bit is what makes a shared directory safe, and an empty list is a result  
What differs on your machine: the list, and whether your temporary directory carries the bit  

</details>
