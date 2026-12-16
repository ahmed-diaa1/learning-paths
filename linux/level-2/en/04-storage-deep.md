# 4 A disk reporting space while mount options block something

Chapter lab: [04-storage-deep-lab.md](04-storage-deep-lab.md)  

## The situation

A file is written to a disk and refuses to execute from another place  
And the first question is the mount options, not the space  

## The command and its output

```
df -T / | tail -1; mount | grep " / " | head -1
```

Real output  

```
/dev/root      ext4 528443064 13092172 515334508   3% /
/dev/vda on / type ext4 (rw,noatime,discard,prjquota)
```

## What it proves and what it does not

What it proves  
The filesystem is `ext4`  
Three percent is used  
And the options are `rw`, `noatime`, `discard` and `prjquota`  

What it does not prove  
It does not prove every directory sits on this disk  
And it does not prove no `noexec` exists on another mount  

And the options that matter  
`noexec` blocks execution  
`nosuid` blocks the high bits  
And `nodev` blocks devices from that mount  

## What breaks it

`df -T` reports the filesystem type but not all its options  
For the options you need `mount` or `/proc/mounts`  

And the case where the command lies  
If a mount sits on top of a directory  
`df` shows the topmost mount  
And whoever assumes the directory is on the original disk is wrong  

## Exercise

Read the filesystem type and its options  
Say whether `noexec` is present  
And compare available space with the usage percentage  

<details>
<summary>Answer</summary>

```
findmnt -no FSTYPE,OPTIONS / 2>/dev/null || mount | grep " / " | head -1
df -h / | tail -1
```

Real output  

```
ext4 rw,noatime,discard,prjquota
/dev/root       504G   13G  492G   3% /
```

The type is `ext4` and the options carry no `noexec`  
And three percent of 504 GB is in use  

So execution is allowed on the root  
And to block execution from a directory you need a separate mount with `noexec`  

</details>
