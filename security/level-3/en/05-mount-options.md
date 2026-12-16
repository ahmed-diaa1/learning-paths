# 5 Mount options rule over files before permissions do

Chapter lab: [05-mount-options-lab.md](05-mount-options-lab.md)  

Permissions decide who reads and writes  
Mount options decide whether a file may execute from there at all  

The difference matters  
A file can carry the execute permission and still not run  

## The exercise

### Step 1: Read the root options

```
grep -E " / " /proc/mounts
```

Real output  

```
/dev/root / ext4 rw,noatime,discard,prjquota 0 0
```

The options are `rw`, `noatime`, `discard` and `prjquota`  
There is no `nosuid` and no `noexec`  

What this proves  
Executables on the root filesystem run normally  
And the high bits take effect there  

### Step 2: See whether temporary directories have their own mount

```
grep -E " /tmp | /home " /proc/mounts
```

Real output  

```
```

No output  

What this proves  
`/tmp` is not on a separate mount  
It is a directory on the root with the same options  

### Step 3: Understand the two options

`nosuid` stops any file on that mount from running with its owner's rights  
`noexec` stops any file on that mount from executing at all  

What this proves  
Both options block a whole class of attack  
The one where someone drops a file in a shared place and waits for another to run it  

### Step 4: Compare with the protection you have

`/tmp` here is protected by the sticky bit  
And the sticky bit prevents deletion, not execution  

What this proves  
The protection in place is partial  
It covers deletion and not execution  

### Step 5: Read the better state

Had `/tmp` been mounted separately with `nosuid,noexec`  
Then even a file written there would not run  

What this proves  
A mount option is stronger than a permission  
Because it acts before permissions do  

### Step 6: See what I could not do

Changing mount options needs administrative rights and a remount  
And this machine does not hold them  

What this proves  
The chapter reads the state and says what would need to change  
And does not claim to have changed anything  

## What changes on your machine

Many distributions mount `/tmp` with `nosuid,nodev,noexec`  
Some put it on `tmpfs` in memory  
And on a server read `/etc/fstab` to see the lasting setting  
