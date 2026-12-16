# 5 Auditing permissions on disk

Chapter lab: [05-permission-audit-lab.md](05-permission-audit-lab.md)  

A permission in Linux has three parts  
The file's owner, the group, and everyone else  

And the tools that read those permissions hunt for specific patterns  
Every pattern carries a different security meaning  

This chapter hunts the three patterns that actually matter  

## The exercise

### Step 1: Create a world-writable file and look at it

```
echo hi > /tmp/wtest; chmod 666 /tmp/wtest; ls -l /tmp/wtest
```

Real output  

```
-rw-rw-rw- 1 sandbox sandbox 3 Dec 15 11:09 /tmp/wtest
```

All three groups carry `rw`  
So any user on the machine may write to this file  

What this proves  
A permission reads left to right  
And the digit 6 means read and write  

### Step 2: Hunt those files on the machine

```
find /tmp -maxdepth 1 -type f -perm -0002
```

Real output  

```
/tmp/wtest
```

The file I made showed up  
Which means the search works  

What this proves  
`-perm -0002` looks for the write bit for everyone else  
And that search is the first tool in any review  

### Step 3: Read the sticky bit

```
ls -ld /tmp
```

Real output  

```
drwxrwxrwt 34 root root 8192 Dec 15 11:09 /tmp
```

The `t` at the end is the sticky bit  
It means anyone may write in the directory  
But nobody may delete another user's file  

What this proves  
`/tmp` is open for writing on purpose  
And the protection comes from one bit, not from closing the directory  

### Step 4: See a directory open without that protection

```
mkdir -p /tmp/wdir; chmod 777 /tmp/wdir; find /tmp -maxdepth 1 -type d -perm -0002
```

Real output  

```
/tmp
/tmp/wdir
```

The new directory appeared in the search  
And the difference between it and `/tmp` is that it has no `t`  

What this proves  
A directory open with no sticky bit means anyone may delete anyone's files  
And that is more dangerous than a single writable file  

### Step 5: Count high-privilege files not owned by root

```
find / -xdev -perm -4000 ! -user root -type f | wc -l
```

Real output  

```
0
```

Not one file carrying that bit with an owner other than root  

What this proves  
The clean state is zero  
And any number above zero deserves a question about where it came from  

### Step 6: Look at the second bit

```
find / -xdev -perm -2000 -type f | head -4
```

Real output  

```
/usr/sbin/pam_extrausers_chkpwd
/usr/sbin/unix_chkpwd
/usr/lib/x86_64-linux-gnu/utempter/utempter
/usr/lib/xorg/Xorg.wrap
```

The `2000` bit makes a file run with the group's rights  
These files belong to password checking and session recording  

What this proves  
The second bit is less famous than the first  
And it still grants real rights over group files  

### Step 7: Clean up what you made

```
rm -rf /tmp/wtest /tmp/wdir
```

What this proves  
A permission review has to clean up after itself  
Otherwise it becomes the problem  

## What changes on your machine

The count of files with the first bit will be larger on a machine with a desktop  
Your `/tmp` may sit on a separate disk or on `tmpfs`  
And some distributions mount `/tmp` with `nosuid`, which is stronger than the sticky bit alone  
