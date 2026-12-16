# 4 Disk, cache, and the difference that misleads

Chapter lab: [04-disk-and-cache-lab.md](04-disk-and-cache-lab.md)  

When you write a file and time it you can get very high numbers  
Those numbers are not the disk's speed  
They are the speed of the memory that took the write  

The gap between the two is not trivial  
The cache misleads in measurement and in safety as well  

## The exercise

### Step 1: Write with the cache

```
dd if=/dev/zero of=/tmp/ddtest2 bs=1M count=64
```

Real output  

```
67108864 bytes (67 MB, 64 MiB) copied, 0.0226101 s, 3.0 GB/s
```

Three gigabytes per second  
Faster than any ordinary disk  

What this proves  
The write returned before the data reached the disk  
The data sits in memory and the disk takes it later  

### Step 2: Write without the cache

```
dd if=/dev/zero of=/tmp/ddtest bs=1M count=64 oflag=direct
```

`oflag=direct` makes the write bypass the cache  

Real output  

```
67108864 bytes (67 MB, 64 MiB) copied, 0.0315814 s, 2.1 GB/s
```

The figure dropped from 3.0 to 2.1 gigabytes per second  
On the same machine and the same file  

What this proves  
The gap between the two readings is the cache  
And a measurement without `direct` measures memory, not disk  

### Step 3: Read the disk counters from the kernel

```
head -3 /proc/diskstats
```

Real output  

```
   1       0 ram0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
   1       1 ram1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
   1       2 ram2 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
```

Each line is a device  
The columns count reads, writes and time spent waiting  

What this proves  
The kernel counts every operation on the device  
And those numbers are the truth the cache does not change  

### Step 4: Read the waiting time in the processor

```
head -1 /proc/stat
```

Real output  

```
cpu  85 7 287 41071 70 0 5 23 0 0
```

The fourth column is time the processor spent busy  
The fifth is time it spent waiting on something external such as the disk  

What this proves  
Waiting is counted separately  
And one column tells you whether the machine is working or waiting  

### Step 5: Tie the wait to the cache

If the write goes to cache the call returns fast  
If the cache fills the write waits on the disk  
And that wait shows up in the fifth column  

What this proves  
High speed is temporary  
The cache absorbs the first burst and the numbers return to reality after it  

### Step 6: See where the cache stops

This machine holds about 2 GB of memory  
And the cache takes part of it  
Write more than is available and the numbers drop suddenly  

What this proves  
A measurement has to be repeated at a larger size  
One number is not enough to judge  

## What changes on your machine

Your disk speed will be far below these figures  
Because the machine I ran this on stores on fast media, not a spinning disk  
And the numbers change with which disk the file lands on  

To measure honestly use `oflag=direct`  
To find out whether the cache is helping you, compare the two figures  
