# Chapter 2 lab: the score that decides who dies

Chapter: [02-oom.md](02-oom.md)  

The lab for chapter two alone  
Expected time is fifteen minutes  

## What you will do

Read the score the kernel gives a process when memory runs out  
Then give two processes very different memory and read the scores again  
And read the adjustment number that can move a service up or down that list  

## What you need

Linux with `cat`, `grep`, `python3`, `sleep`  
Nothing that needs root  

## Steps

1 A small process, and its score

```
sleep 60 &
S=$!
cat /proc/$S/oom_score
cat /proc/$S/oom_score_adj
grep VmRSS /proc/$S/status
```

2 A process holding a large block of memory, and its score

```
python3 -c "
import time
x = bytearray(200*1024*1024)
print('allocated', flush=True)
time.sleep(10)
" &
H=$!
sleep 1
cat /proc/$H/oom_score
grep VmRSS /proc/$H/status
```

3 Stop both

```
kill $S $H
```

## What success looks like

Step 1 prints a score around 660, then `0`, then resident memory of about two thousand kB  
Step 2 prints a score a few dozen higher than the first one, with resident memory around two hundred thousand kB  

The point is the size of the difference: two hundred times the memory moved the score by about seventy points, because the score is not proportional to memory in a straight line  
If your two scores are identical, your kernel was built without the memory part of the score, and `oom_score_adj` is then the only lever you have  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: volatile -->

```
sleep 60 & S=$!
cat /proc/$S/oom_score; cat /proc/$S/oom_score_adj; grep VmRSS /proc/$S/status
python3 -c "
import time
x = bytearray(200*1024*1024)
print('allocated', flush=True)
time.sleep(10)
" & H=$!
sleep 1
cat /proc/$H/oom_score; grep VmRSS /proc/$H/status
kill $S $H
```

Real output from the machine I ran it on

```
666
0
VmRSS:	    2020 kB
allocated
736
VmRSS:	  213204 kB
```

What it proves: the kernel scores every process before it needs to, the score grows with memory, and `oom_score_adj` is the number a person can set to protect a service  
What differs on your machine: the scores, and whether the kernel exposes the memory part at all  

</details>
