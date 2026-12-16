# 6 Real time and processor time

Chapter lab: [06-real-time-vs-cpu-time-lab.md](06-real-time-vs-cpu-time-lab.md)  

When you say a command took a second, one question has to follow  
A second of what  

There is the time the wall clock passes  
And the time the processor actually worked  

The gap between them tells you whether the command waited or worked  

## The exercise

### Step 1: Time a command that works on the processor

```
TIMEFORMAT="real=%3R user=%3U sys=%3S"
time python3 -c "
s=0
for i in range(8*10**6): s+=i
print(s)
"
```

`real` is wall clock time  
`user` is processor time in your own code  
`sys` is processor time in the kernel  

Real output  

```
31999996000000
real=0.497 user=0.496 sys=0.000
```

Real time 497 milliseconds  
Processor time 496  
A gap of one millisecond  

What this proves  
This loop ran on the processor the whole time  
It waited for nothing  

### Step 2: Understand what equality means

If `user` is close to `real` the work is on the processor  
If `real` is far above `user` the process was waiting  

What this proves  
Comparing the two figures is the diagnosis  
Not either figure alone  

### Step 3: Note the zero in `sys`

`sys` came out 0.000  
Even though the loop prints at the end  

What this proves  
The loop itself made no kernel calls  
And the printing happened at the last instant, too small to show  

### Step 4: Compare with a command that waits

```
TIMEFORMAT="real=%3R user=%3U sys=%3S"
time sleep 1
```

Real output  

```
real=1.003 user=0.000 sys=0.000
```

A full second of real time  
And zero processor time  

What this proves  
Real time passes even with no work  
And that is the fundamental difference between the two  

### Step 5: Read the kernel's processor counters

```
head -1 /proc/stat
```

Real output  

```
cpu  85 7 287 41071 70 0 5 23 0 0
```

The fourth column is processor time spent working  
The fifth is time spent waiting  

What this proves  
The kernel itself separates the two states  
And this file is the source every figure is computed from  

### Step 6: Tie this to load

A server on one core serving many requests  
Its processor time approaches its real time  
And once it passes them real time grows far above because requests queue  

What this proves  
The gap between the two figures is the first sign the machine cannot keep up  

### Step 7: State what could not be measured

The measurement here is on one core because this machine has one  
Measuring distribution across many cores needs a bigger machine  

What this proves  
The machine's limits bound the chapter's limits  
And the chapter says so instead of claiming it measured everything  

## What changes on your machine

The figures differ with your processor's speed  
On many cores `user` may exceed `real` because the work spreads  
And on a busy machine the figures shift  
