# Chapter 3 lab: a ceiling that was set and a machine that is full

Chapter: [03-memory-running-out.md](03-memory-running-out.md)  

The lab for chapter three alone  
Expected time is ten minutes  

## What you will do

Read how much memory the machine can still hand out  
Read the number that decides whether a process is protected from the kill  
And read the waiting figures that rise before memory actually runs out  

## What you need

Linux with `grep`, `cat`, `sleep`, `kill`  
Nothing that needs root, and nothing here takes the machine down  

## Steps

1 Read what is available, not what is free

```
grep -E '^(MemTotal|MemAvailable)' /proc/meminfo
```

2 Read a process's adjustment, which is the lever a person sets

```
sleep 60 &
S=$!
cat /proc/$S/oom_score_adj
kill $S
```

3 Read the waiting figures

```
cat /proc/pressure/memory
```

## What success looks like

Step 1 prints two numbers in kB, and `MemAvailable` is the one that answers whether a new program can start  
Step 2 prints `0`, which means the process is neither protected nor pushed forward  
Step 3 prints `some` and `full` lines, and the `avg300` figures are the ones that show a trend rather than a moment  

A real out of memory kill takes a whole machine down and is not something to do to a machine you are working on, so this lab stops at the readings that predict it  
If `avg300` in step 3 is above zero while the memory figures look comfortable, something is waiting on memory and that is the finding  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: volatile -->

```
grep -E '^(MemTotal|MemAvailable)' /proc/meminfo
sleep 60 & S=$!; cat /proc/$S/oom_score_adj; kill $S
cat /proc/pressure/memory
```

Real output from the machine I ran it on

This output depends on the machine it was recorded on: the numbers, the sizes and the timing change from one host to the next

```
MemTotal:        2040788 kB
MemAvailable:    1628512 kB
0
some avg10=0.00 avg60=0.00 avg300=0.00 total=4602
full avg10=0.00 avg60=0.00 avg300=0.00 total=12
```

What it proves: available memory is a prediction and pressure is a measurement of waiting, and `oom_score_adj` is the one number a person sets to decide who is protected  
What differs on your machine: the sizes and whether your kernel has pressure accounting  

</details>
