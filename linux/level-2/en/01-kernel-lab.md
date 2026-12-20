# Chapter 1 lab: the kernel tells you what it is running on

Chapter: [01-kernel.md](01-kernel.md)  

The lab for chapter one alone  
Expected time is ten minutes  

## What you will do

Ask the running kernel its version, its machine type and how many processors it sees  
Read the options the root filesystem was mounted with  
And read the file that holds the parameters the kernel was started with  

## What you need

Linux with `uname`, `findmnt`, `grep`  
Nothing that needs root  

## Steps

1 Ask the kernel three things

```
uname -r
uname -m
grep -c ^processor /proc/cpuinfo
grep -m1 'model name' /proc/cpuinfo
```

2 Read the mount options of the root filesystem

```
findmnt -no OPTIONS /
```

3 Read the boot parameters

```
cat /proc/cmdline
```

## What success looks like

Step 1 prints a version like `6.8.0-45-generic`, then `x86_64` or `aarch64`, then a count, then the processor model  
Step 2 prints a comma separated list of mount options with no spaces  
Step 3 prints one long line of `key=value` pairs  

I am not pasting my own line from step 3: it carries the parameters of the machine I write from, and yours will be entirely different  
What matters is the shape: pairs of a name, an equals sign and a value, separated by spaces  

If `findmnt` is missing, `mount | grep ' / '` prints the same options  
If step 1 prints a count of `0`, your `cpuinfo` is not readable in that environment, which happens inside some containers  

## Mark yourself

<details>
<summary>Answer</summary>

```
uname -r; uname -m; grep -c ^processor /proc/cpuinfo; grep -m1 'model name' /proc/cpuinfo
findmnt -no OPTIONS /
```

Real output from the machine I ran it on

```
7.3.4
x86_64
1
model name	: Intel(R) Xeon(R) Platinum 8375C CPU @ 2.90GHz
ro,nosuid,nodev,noatime,discard,prjquota
```

What it proves: the version, the architecture, the processor count and the mount options are all facts the kernel publishes, not things you infer  
What differs on your machine: every one of these lines, and that is expected  

</details>
