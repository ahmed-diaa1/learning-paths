# Chapter 7 lab: the disk says there is space and the write fails

Chapter: [07-storage.md](07-storage.md)  

The lab for chapter seven alone  
It does not need the chapters after it  
Expected time is fifteen minutes  

## What you will do

Read free space in bytes and free space in inodes  
Write a real file of a known size and watch the counter move  
Then find a file that was deleted and is still holding space  

## What you need

Linux with `df`, `du`, `fallocate`, `rm`, and either `lsof` or the `proc` directory  
Nothing that needs root  

## Steps

1 Read the space and the inodes of one filesystem

```
df -h /tmp | tail -1
df -i /tmp | tail -1
```

2 Write a file of a known size and look at both numbers again

```
fallocate -l 200M /tmp/lab/big.bin
du -sh /tmp/lab/big.bin
df -h /tmp | tail -1
```

3 Delete it and watch the number come back

```
rm -f /tmp/lab/big.bin
df -h /tmp | tail -1
```

4 Make a file that stays open after it is deleted

```
python3 -c "
import os, time
f = open('/tmp/lab/hold.bin', 'wb'); f.write(b'x' * 1048576); f.flush()
os.remove('/tmp/lab/hold.bin')
time.sleep(30)
" &
```

5 While that sleeps, find it

```
lsof +L1 2>/dev/null | grep hold
```

## What success looks like

Step 1 prints two lines, one with size in human units and one with inode counts  
Step 2 prints `200M` for `du` and the used column in `df` moves up by about that much  
Step 3 prints the used column back where it started  
Step 4 returns your prompt, because the process went to the background  
Step 5 prints one line naming `hold.bin` with `(deleted)` after the path  

If `lsof` is not installed, `ls -l /proc/*/fd 2>/dev/null | grep deleted` finds the same thing from the `proc` directory  

If `df` does not move in step 2, your `/tmp` may be a memory filesystem, and then the size shows under `tmpfs` rather than the root filesystem  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: not-reproducible -->

<!-- labcheck: needs /tmp/lab -->

This output depends on state an earlier chapter created, and the steps above assume it is there

```
df -h /tmp | tail -1; df -i /tmp | tail -1
fallocate -l 200M /tmp/lab/big.bin && du -sh /tmp/lab/big.bin && df -h /tmp | tail -1
rm -f /tmp/lab/big.bin && df -h /tmp | tail -1
```

Real output from the machine I ran it on

```
/dev/root       504G  8.0G  497G   2% /
/dev/root      33554432 174129 33380303   1% /
200M	/tmp/lab/big.bin
/dev/root       504G  8.2G  496G   2% /
/dev/root       504G  8.0G  497G   2% /
```

And the deleted file still held open

```
python3 1778 sandbox    4w   REG  254,0  1048576     0 174125 /tmp/lab/hold.bin (deleted)
```

What it proves: `df` counts what the filesystem holds and `du` counts what a directory's files add up to, a deleted file with an open handle keeps its space, and inodes run out separately from bytes  
What differs on your machine: the filesystem name, the sizes, and the process numbers  

</details>
