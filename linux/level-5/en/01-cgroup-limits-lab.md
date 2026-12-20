# Chapter 1 lab: the ceiling that is not in the files you were reading

Chapter: [01-cgroup-limits.md](01-cgroup-limits.md)  

The lab for chapter one alone  
Expected time is fifteen minutes  

## What you will do

Find which cgroup your shell belongs to  
Read what that cgroup is allowed to use  
And find out which of the limit files your machine does not give you at all  

## What you need

Linux with cgroup v2 mounted, and `cat`, `ls`  
Nothing that needs root  

## Steps

1 Find your cgroup

```
cat /proc/self/cgroup
```

2 List the control files that exist

```
ls /sys/fs/cgroup | head -6
```

3 Read the limit files, including the ones that are not there

```
cat /sys/fs/cgroup/memory.max
cat /sys/fs/cgroup/cpu.max
cat /sys/fs/cgroup/memory.pressure
```

## What success looks like

Step 1 prints one line ending in `::/`, which means the shell is in the root of the unified hierarchy  
Step 2 lists the control files the kernel publishes there  
Step 3 prints the pressure figures and, on the machine I ran this on, says the other two files do not exist  

A missing `memory.max` is not an error in your command: it means the memory controller is not delegated to that cgroup, so nothing above you has set a ceiling you can read  
That is the chapter's first lesson, and the second one is in the pressure file, which measures waiting rather than a ceiling  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: volatile -->

```
cat /proc/self/cgroup
ls /sys/fs/cgroup | head -6
cat /sys/fs/cgroup/memory.pressure
```

Real output from the machine I ran it on

This output depends on the machine it was recorded on: the numbers, the sizes and the timing change from one host to the next

```
0::/
cgroup.controllers
cgroup.max.depth
cgroup.max.descendants
cgroup.pressure
cgroup.procs
cgroup.stat
some avg10=0.00 avg60=0.00 avg300=0.00 total=4602
full avg10=0.00 avg60=0.00 avg300=0.00 total=12
```

What it proves: the cgroup is a directory tree of permissions over resources, the files that exist tell you what is being metered, and a missing file is itself an answer  
What differs on your machine: the path in step 1 and which controllers are delegated to you  

</details>
