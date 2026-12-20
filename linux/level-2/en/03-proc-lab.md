# Chapter 3 lab: read one process out of proc

Chapter: [03-proc.md](03-proc.md)  

The lab for chapter three alone  
Expected time is ten minutes  

## What you will do

Start a process, then read its state, its memory, its threads, its group, its open files, its cgroup and its limits straight from its directory in `proc`  

## What you need

Linux with `ps`, `grep`, `ls`, `cat`, `sleep`, `kill`  
Nothing that needs root, and you read your own process only  

## Steps

1 Start a sleeper and read its state

```
sleep 60 &
SP=$!
grep -E '^(Name|State|VmRSS|Threads|Groups)' /proc/$SP/status
```

2 Read its open files and its cgroup

```
ls -l /proc/$SP/fd
cat /proc/$SP/cgroup
```

3 Read its limits, then stop it

```
grep 'Max open files' /proc/$SP/limits
kill $SP
```

## What success looks like

Step 1 prints five lines: the name `sleep`, a state letter, resident memory in kB, a thread count of 1, and your group number  
Step 2 prints three file descriptors, numbered 0, 1 and 2, and one cgroup line  
Step 3 prints one limits line with two numbers, the soft limit and the hard limit  

If step 2 shows a permission error on `fd`, you are reading another user's process; read your own  
If step 1 shows `State: Z`, the process is a zombie waiting for its parent to collect it, which is chapter 10's subject  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: not-reproducible -->

<!-- labcheck: volatile -->

```
sleep 60 &
SP=$!
grep -E '^(Name|State|VmRSS|Threads|Groups)' /proc/$SP/status
ls -l /proc/$SP/fd
grep 'Max open files' /proc/$SP/limits
kill $SP
```

Real output from the machine I ran it on

```
Name:	sleep
State:	R (running)
Groups:	1000 
VmRSS:	    1084 kB
Threads:	1
total 0
lr-x------ 1 sandbox sandbox 64 Dec 20 22:05 0 -> /dev/null
l-wx------ 1 sandbox sandbox 64 Dec 20 22:05 1 -> pipe:[85360]
l-wx------ 1 sandbox sandbox 64 Dec 20 22:05 2 -> pipe:[85360]
Max open files            1024                 4096                 files     
```

What it proves: a process is a directory of facts, and every tool that shows you a process is reading that directory  
What differs on your machine: the numbers, the group, and the pipe numbers  

</details>
