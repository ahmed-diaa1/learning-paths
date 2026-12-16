# Chapter 4 lab: the write that finished before it happened

Chapter: [04-disk-and-cache.md](04-disk-and-cache.md)  

The lab for chapter four alone  
Expected time is fifteen minutes  

## What you will do

Write the same block twice, once through the cache and once straight to the disk  
Compare the two speeds  
Then read the kernel counters that say how much is still waiting to be written  

## What you need

Linux with `dd`, `sync`, `grep`, and a filesystem that accepts direct writes  
Nothing that needs root  

## Steps

1 Write through the cache

```
time dd if=/dev/zero of=/tmp/lab/cache.bin bs=1M count=64
```

2 Write straight to the disk

```
time dd if=/dev/zero of=/tmp/lab/direct.bin bs=1M count=64 oflag=direct
```

3 Read what the kernel still holds

```
grep -E '^(nr_dirty|nr_writeback|pgpgout)' /proc/vmstat
```

4 Clean up

```
rm -f /tmp/lab/cache.bin /tmp/lab/direct.bin
```

## What success looks like

Step 1 finishes several times faster than step 2, and both report the same number of bytes  
Step 3 prints a dirty count, a writeback count and a total of pages written out since boot  

The first write did not reach the disk when the command returned; it reached the cache, which is why the speed is not a disk speed  
If `oflag=direct` fails with `Invalid argument`, your filesystem does not support direct writes there, and the comparison needs another filesystem  

## Mark yourself

<details>
<summary>Answer</summary>

```
time dd if=/dev/zero of=/tmp/lab/cache.bin bs=1M count=64
time dd if=/dev/zero of=/tmp/lab/direct.bin bs=1M count=64 oflag=direct
grep -E '^(nr_dirty|nr_writeback|pgpgout)' /proc/vmstat
```

Real output from the machine I ran it on

```
67108864 bytes (67 MB, 64 MiB) copied, 0.0160115 s, 4.2 GB/s

real	0m0.017s
user	0m0.000s
sys	0m0.017s
67108864 bytes (67 MB, 64 MiB) copied, 0.0388249 s, 1.7 GB/s

real	0m0.040s
user	0m0.000s
sys	0m0.006s
nr_dirty 5
nr_writeback 1
pgpgout 153104
```

What it proves: a fast write is a statement about the cache, the same bytes take two and a half times longer when they must land on the disk, and the counters say how much has not landed yet  
What differs on your machine: both speeds, and the counter values  

</details>
