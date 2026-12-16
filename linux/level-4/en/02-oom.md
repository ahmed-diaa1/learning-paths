# 2 Who the kernel kills when memory runs out

Chapter lab: [02-oom-lab.md](02-oom-lab.md)  

When memory runs out the kernel does not stop. It picks a process and kills it, and the pick is not random: each process has a score computed from how much memory it holds.  

## The numbers

| File | Meaning |
|---|---|
| `oom_score` | the process score, the higher the likelier to be killed |
| `oom_score_adj` | a manual adjustment from -1000 to 1000 |

An `oom_score_adj` of -1000 means this process is never killed, which is what people set on a service that must survive.  

## The lab

### Step 1: read a process score

```
cat /proc/1/oom_score
cat /proc/self/oom_score
cat /proc/self/oom_score_adj
```

Real output:  

```
0
666
0
```

What this proves: process 1 scores zero because it holds little memory, and the shell that ran the command scores 666 because it holds more. The adjustment is zero in both cases, meaning nobody tuned it.  

### Step 2: understand that the score moves

The score is computed from the share of memory the process holds, so it grows as the process grows.  

What this proves: the process eating the most memory is the first candidate for the kill, which makes sense for the system and not for the work, because the important process may be the one eating the most.  

### Step 3: know that the adjustment protects

A service that matters and holds a lot of memory gets its `oom_score_adj` set to a large negative number so the kernel picks something else.  

What this proves: protection from the kill is a decision you make, not something that happens on its own.  

## Wrong ideas

The kernel always kills the biggest process. It kills the highest score, and the score is affected by the manual adjustment.  

A kill means the machine has a memory problem. The kill can be correct and the system working as designed, and the real question is whether the process killed should have been the one.  

## What will differ on your machine

The numbers. What stays is reading the score before concluding.  

## Something that makes a difference

When a service falls over with no clear reason, check its `oom_score` first. The log carries a line saying the kernel killed it, and that is faster than reading the code.  
