# Chapter 5 lab: the options that decide before the permissions do

Chapter: [05-mount-options.md](05-mount-options.md)  

The lab for chapter 5 alone  
Expected time is ten minutes  

## What you will do

Read the options a filesystem was mounted with, then work out what each one leaves open  
And find the one option that would make a write fail no matter who owns the file  

## What you need

Linux with `findmnt`  
Nothing that needs root  

## Steps

1 The options of the root filesystem

```
findmnt -no TARGET,FSTYPE,OPTIONS /
```

2 The same for the temporary directory

```
findmnt -no TARGET,FSTYPE,OPTIONS /tmp 2>/dev/null || echo "no separate mount for /tmp"
```

## What success looks like

Step 1 prints one line with the target, the filesystem type and the options, `rw,noatime,discard,prjquota` on the machine I ran this on  
Step 2 prints the same for `/tmp` if it is a separate filesystem, and says so if it is not  

Read the options one at a time: `rw` means writes are allowed at all, `noatime` means the access time is not updated, `discard` passes deletions to the device, `prjquota` enables project quotas  
The one to look for is `ro`: with it on the mount, no permission on any file inside can make a write succeed  
If your options include `nosuid` or `noexec`, those are two more that change what a file is allowed to do regardless of its own mode  

## Mark yourself

<details>
<summary>Answer</summary>

```
findmnt -no TARGET,FSTYPE,OPTIONS /
findmnt -no TARGET,FSTYPE,OPTIONS /tmp 2>/dev/null || echo "no separate mount for /tmp"
```

Real output from the machine I ran it on

```
/      ext4   ro,nosuid,nodev,noatime,discard,prjquota
/tmp   ext4   rw,nosuid,nodev,noatime,discard,prjquota
```

What it proves: the mount decides what is possible for the whole tree, and the file modes only decide who, inside what the mount already allows  
What differs on your machine: the filesystem type and the options  

</details>
