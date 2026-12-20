# Chapter 8 lab: four jobs on one processor

Chapter: [08-one-core-parallelism.md](08-one-core-parallelism.md)  

The lab for chapter eight alone  
Expected time is ten minutes  

## What you will do

Run four equal jobs one after another and time it  
Run the same four at the same time and time that  
On one processor the second number is the interesting one  

## What you need

Linux with `time`, `sh`, `nproc`  
Nothing that needs root  

## Steps

1 See how many processors you have

```
nproc
```

2 Four jobs, one after another

```
time (for i in 1 2 3 4; do sh -c 'i=0; while [ $i -lt 150000 ]; do i=$((i+1)); done'; done)
```

3 The same four, all at once

```
time (for i in 1 2 3 4; do sh -c 'i=0; while [ $i -lt 150000 ]; do i=$((i+1)); done' & done; wait)
```

## What success looks like

On a machine with one processor, the two `real` times come out close to each other, and the second one is usually a little longer because four processes now take turns  
On a machine with several processors the parallel run is close to a quarter of the sequential one  
Either way the sum of `user` and `sys` stays about the same, because the same work was done  

If the parallel run is much faster on a one processor machine, the loop is so short that process start up dominates and you are measuring the shell, not the work; raise the count  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: volatile -->

```
nproc
time (for i in 1 2 3 4; do sh -c 'i=0; while [ $i -lt 150000 ]; do i=$((i+1)); done'; done)
time (for i in 1 2 3 4; do sh -c 'i=0; while [ $i -lt 150000 ]; do i=$((i+1)); done' & done; wait)
```

Real output from the machine I ran it on

```
1

real	0m2.354s
user	0m0.760s
sys	0m0.000s

real	0m2.036s
user	0m0.760s
sys	0m0.008s
```

What it proves: concurrency is not speed, four jobs on one processor finish in the same total time as one after another, and only more processors or less work changes that  
What differs on your machine: your processor count and your figures  

</details>
