# 8 One core and the parallelism that saves nothing

Chapter lab: [08-one-core-parallelism-lab.md](08-one-core-parallelism-lab.md)  

Parallelism saves time when there is more than one core  
With one core two processes share the same time  

The measurement shows this in two figures  
Real time and processor time  

## The exercise

### Step 1: Time a single process

```
TIMEFORMAT='real=%3R user=%3U sys=%3S'
time python3 -c "
s=0
for i in range(4*10**6): s+=i
"
```

Real output  

```
real=0.249 user=0.240 sys=0.008
```

About a quarter second  
And processor time close to real time  

What this proves  
This process consumed a full core for a quarter second  

### Step 2: Run two at once

```
time ( python3 -c "
s=0
for i in range(4*10**6): s+=i
" & python3 -c "
s=0
for i in range(4*10**6): s+=i
" & wait )
```

`&` runs each in the background  
And `wait` waits for both  

Real output  

```
real=0.498 user=0.490 sys=0.008
```

Real time doubled  
And processor time doubled too  

What this proves  
Nothing was saved  
The two processes shared one core, one after the other  

### Step 3: Read the core count

```
nproc; grep -c ^processor /proc/cpuinfo
```

Real output  

```
1
1
```

One core  

What this proves  
This number explains the result above  
And parallelism is not magic, it depends on hardware  

### Step 4: Understand when parallelism does save

With four cores and four processes each wanting one  
Real time stays like a single process  
And processor time becomes the sum of four  

What this proves  
The gap between the two figures tells you whether anything was saved  

### Step 5: Tie this to real load

A server with one core serving concurrent requests  
Every request waits for the one before it  
And the fix is not in the code  
It is in the hardware or in doing less work  

What this proves  
Counting cores is a first step before any optimisation  

### Step 6: State what could not be measured

Measuring distribution across several cores needs a machine with several  
And this machine has one  

What this proves  
The chapter states that limit plainly  
And does not claim to have measured what is not there  

## What changes on your machine

Your core count will be larger  
With four cores you will see real time stay flat while processor time multiplies  
And on a busy machine the figures shift  
