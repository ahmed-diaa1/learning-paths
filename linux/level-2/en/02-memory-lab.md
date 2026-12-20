# Chapter 2 lab: the memory is free and the machine still kills processes

Chapter: [02-memory.md](02-memory.md)  

The lab for chapter two alone  
Expected time is ten minutes  

## What you will do

Read memory two ways: the summary that `free` prints and the fields the kernel publishes  
Then read the pressure file, which answers a different question from both  

## What you need

Linux with `free`, `grep`, `cat`  
Nothing that needs root  

## Steps

1 Read the summary

```
free -m
```

2 Read the fields the summary is built from

```
grep -E '^(MemTotal|MemAvailable|SwapTotal|SwapFree)' /proc/meminfo
```

3 Read the pressure figures

```
cat /proc/pressure/memory
```

## What success looks like

Step 1 prints a header, one line starting with `Mem:` and one with `Swap:`  
Step 2 prints four lines, each a number and `kB`  
Step 3 prints two lines, `some` and `full`, each with three averages and a total  

If step 1 shows `free` near zero and `available` large, that is normal and it is the whole point of the chapter: the cache is holding memory that can be given back  
If step 3 fails with no such file, your kernel was built without pressure accounting, and then the answer comes from the swap and cache figures alone  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: volatile -->

```
free -m
grep -E '^(MemTotal|MemAvailable|SwapTotal|SwapFree)' /proc/meminfo
cat /proc/pressure/memory
```

Real output from the machine I ran it on

This output depends on the machine it was recorded on: the numbers, the sizes and the timing change from one host to the next

```
               total        used        free      shared  buff/cache   available
Mem:            1992         119        1282           0         590        1637
Swap:              0           0           0
MemTotal:        2040788 kB
MemAvailable:    1676604 kB
SwapTotal:             0 kB
SwapFree:              0 kB
some avg10=0.00 avg60=0.00 avg300=0.00 total=4602
full avg10=0.00 avg60=0.00 avg300=0.00 total=12
```

What it proves: `free` is a summary of the fields, `available` is the number that answers whether a new program can start, and pressure measures waiting rather than quantity  
What differs on your machine: the sizes, and whether you have swap at all  

</details>
