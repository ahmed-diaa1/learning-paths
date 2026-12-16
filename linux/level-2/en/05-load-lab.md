# Chapter 5 lab: the load number is high and nothing is working

Chapter: [05-load.md](05-load.md)  

The lab for chapter five alone  
Expected time is fifteen minutes  

## What you will do

Read the load number, then read what the kernel is actually doing behind it  
And watch one command's system calls so you can see where time goes without guessing  

## What you need

Linux with `cat`, `nproc`, `vmstat`, and `strace` if it is installed  
Nothing that needs root  

## Steps

1 Read the load and how many processors are behind it

```
cat /proc/loadavg
nproc
```

2 Watch the run queue and the wait column for three seconds

```
vmstat 1 3
```

3 Count the system calls one small command makes

```
strace -c -f sh -c 'ls /tmp > /dev/null' 2>&1 | tail -4
```

## What success looks like

Step 1 prints four fields: three load averages, then a pair like `1/79` which is running processes over all processes  
Step 2 prints a header and three rows, and the columns to read are `r`, `b` and `wa`  
Step 3 prints a table ending with a `total` line and the number of calls  

The number that matters in step 1 is the last pair, not the first three: a load of 1 on a machine with 1 processor is full, and the same load on 8 processors is idle  
If `strace` is not installed, `vmstat` alone still answers the question the chapter asks  

## Mark yourself

<details>
<summary>Answer</summary>

```
cat /proc/loadavg; nproc
vmstat 1 3 | tail -3
strace -c -f sh -c 'ls /tmp > /dev/null' 2>&1 | tail -4
```

Real output from the machine I ran it on

```
0.14 0.05 0.02 1/79
1
 0  0      0 1677392  70004 215268    0    0   335    25  146  172  0  0 99  0  0
 0  0      0 1677392  70004 215276    0    0     0     0  109  112  0  0 100  0  0
 0  0      0 1677392  70012 215268    0    0     0   332  116  129  0  0 100  0  0
  0.00    0.000000           0         2           rseq
------ ----------- ----------- --------- --------- ----------------
100.00    0.000000           0       152        18 total
```

What it proves: load is a count of work, `r` and `b` and `wa` say what kind of work, and the system call count says what a command really did  
What differs on your machine: the numbers, and whether `strace` is installed  

</details>
