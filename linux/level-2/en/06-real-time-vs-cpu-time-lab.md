# Chapter 6 lab: one second of wall clock and one second of processor

Chapter: [06-real-time-vs-cpu-time.md](06-real-time-vs-cpu-time.md)  

The lab for chapter six alone  
Expected time is ten minutes  

## What you will do

Time a command that waits and a command that works  
Then read the two clocks the kernel keeps for a process, in ticks, from its own file  

## What you need

Linux with `time`, `sh`, `awk`  
Nothing that needs root  

## Steps

1 Time a command that mostly waits

```
time sleep 1
```

2 Time a command that mostly works

```
time sh -c 'i=0; while [ $i -lt 300000 ]; do i=$((i+1)); done'
```

3 Read the two clocks of a running process

```
sh -c 'i=0; while [ $i -lt 300000 ]; do i=$((i+1)); done' &
L=$!
sleep 0.2
awk '{print "utime="$14, "stime="$15}' /proc/$L/stat
wait $L
```

## What success looks like

Step 1 prints `real` about one second, with `user` and `sys` near zero  
Step 2 prints `real`, `user` and `sys` that add up close to `real`, because the process was on the processor the whole time  
Step 3 prints two numbers in ticks, and `utime` is the larger one for a busy loop  

If step 2 shows `user` much smaller than `real`, the machine was busy with other work while your loop ran, and that is the measurement, not a mistake  
If step 3 prints nothing, the loop finished before you read it; raise the count  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: volatile -->

```
time sleep 1
sh -c 'i=0; while [ $i -lt 300000 ]; do i=$((i+1)); done' &
L=$!; sleep 0.2; awk '{print "utime="$14, "stime="$15}' /proc/$L/stat; wait $L
```

Real output from the machine I ran it on

This output depends on the machine it was recorded on: the numbers, the sizes and the timing change from one host to the next

```
real	0m1.001s
user	0m0.000s
sys	0m0.001s
utime=13 stime=0
```

What it proves: real time is the clock on the wall and processor time is work done, and a program can spend a second of one and none of the other  
What differs on your machine: the figures, and the tick counts  

</details>
