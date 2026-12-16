# Chapter 4 lab: the mount options decide before the permissions do

Chapter: [04-storage-deep.md](04-storage-deep.md)  

The lab for chapter four alone  
Expected time is fifteen minutes  

## What you will do

Read the options a filesystem was mounted with  
Then try to write where those options forbid it  
And read the disk activity counters to see the difference between a busy disk and a slow one  

## What you need

Linux with `findmnt`, `df`, `iostat` or `vmstat`  
Nothing that needs root  

## Steps

1 Read the mount options of two filesystems

```
findmnt -no TARGET,FSTYPE,OPTIONS / /tmp 2>/dev/null | head -4
```

2 Read the space and the inodes

```
df -h /tmp | tail -1
df -i /tmp | tail -1
```

3 Read the disk counters

```
iostat -x 2>/dev/null | head -6
```

## What success looks like

Step 1 prints one line per mount with the target, the filesystem type and the options  
Step 2 prints two lines, one for bytes and one for inodes  
Step 3 prints a CPU summary and a device table header  

On the machine I ran this on, `iostat` prints the header and an empty device table, because the disk is not exposed to the machine that way  
If your table is empty too, `vmstat 1 3` gives you the same kind of answer from the `bi` and `bo` columns  

If step 1 shows `ro` on a mount you expected to write to, that option is the reason your write fails, not the permissions on the file  

## Mark yourself

<details>
<summary>Answer</summary>

```
findmnt -no TARGET,FSTYPE,OPTIONS / /tmp 2>/dev/null | head -4
df -h /tmp | tail -1; df -i /tmp | tail -1
iostat -x 2>/dev/null | head -6
```

Real output from the machine I ran it on

```
/               ext4   rw,noatime,discard,prjquota
/dev/root       504G  8.0G  497G   2% /
/dev/root      33554432 174129 33380303   1% /
Linux 7.3.4 (modal) 	12/16/26 	_x86_64_	(1 CPU)

avg-cpu:  %user   %nice %system %iowait  %steal   %idle
           0.18    0.00    0.22    0.39    0.07   99.14

Device            r/s     rkB/s     rrqm/s  %rrqm r_await rareq-sz     w/s     wkB/s     wrqm/s  %wrqm w_await wareq-sz     d/s     dkB/s     drqm/s  %drqm d_await dareq-sz     f/s f_await  aqu-sz  %util
```

What it proves: the mount decides what is allowed on the whole tree before any file permission is consulted, and the counters tell you whether the disk is working or waiting  
What differs on your machine: the filesystem names, the options, and whether your disk shows up in `iostat` at all  

</details>
