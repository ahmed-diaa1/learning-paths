# Chapter 5 lab: one process, five files, no tools

Chapter: [05-read-a-process.md](05-read-a-process.md)  

The lab for chapter five alone  
Expected time is fifteen minutes  

## What you will do

Take one process and read five things about it straight from its directory, without `ps`, `top` or `lsof`  
The binary it came from, its memory map, its counters, its pages and its open files  

## What you need

Linux with `cat`, `head`, `ls`, `sleep`, `kill`  
Nothing that needs root, and only your own process  

## Steps

1 Start a sleeper

```
sleep 30 &
S=$!
```

2 Read the binary it came from

```
ls -l /proc/$S/exe
```

3 Read the first lines of its memory map

```
head -2 /proc/$S/maps
```

4 Read its input and output counters

```
cat /proc/$S/io
```

5 Read its page counts, then stop it

```
cat /proc/$S/statm
kill $S
```

## What success looks like

Step 2 prints a symlink ending in `-> /usr/bin/sleep`, which is the file on disk the process is running  
Step 3 prints two lines starting with an address range and ending with a path, and the first is usually the binary itself  
Step 4 prints seven counters, and `rchar` and `wchar` are characters moved, not bytes read from the disk  
Step 5 prints seven numbers, where the first is total pages and the second is resident pages  

If step 3 prints nothing, the process ended before you read it; start a longer sleeper  
If step 2 shows a path ending in ` (deleted)`, the binary was replaced or removed while the process kept running, which is what an upgrade looks like from the inside  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: volatile -->

```
sleep 30 &
S=$!
ls -l /proc/$S/exe
head -2 /proc/$S/maps
cat /proc/$S/io
cat /proc/$S/statm
kill $S
```

Real output from the machine I ran it on

This output depends on the machine it was recorded on: the numbers, the sizes and the timing change from one host to the next

```
lrwxrwxrwx 1 sandbox sandbox 0 Dec 20 22:06 /proc/8/exe -> /usr/bin/sleep
55e4a259f000-55e4a25a1000 r--p 00000000 fe:00 15073                      /usr/bin/sleep
55e4a25a1000-55e4a25a5000 r-xp 00002000 fe:00 15073                      /usr/bin/sleep
rchar: 4208
wchar: 0
syscr: 10
syscw: 0
read_bytes: 0
write_bytes: 0
cancelled_write_bytes: 0
805 505 478 4 0 89 0
```

What it proves: every tool that describes a process is reading these files, and the files answer questions the tools do not show by default  
What differs on your machine: the addresses, the inode numbers and the counters  

</details>
