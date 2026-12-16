# Chapter 2 lab: the numbers in proc stat, read as numbers

Chapter: [02-procstat.md](02-procstat.md)  

The lab for chapter two alone  
Expected time is fifteen minutes  

## What you will do

Read the first line of `proc/stat` twice with a second between them  
Work out from the difference how much of that second the processor spent busy  
Then read the counters that count events rather than time  

## What you need

Linux with `head`, `grep`, `sleep`, `awk`  
Nothing that needs root  

## Steps

1 Take the first sample

```
head -1 /proc/stat
sleep 1
head -1 /proc/stat
```

2 Read the counters that count events

```
grep -E '^(ctxt|btime|processes)' /proc/stat
```

3 Turn two samples into a percentage, with the fields named

```
awk 'FNR==1 {for (i=2;i<=NF;i++) a[i]=$i; next} {busy=0; tot=0; for (i=2;i<=NF;i++) {d=$i-a[i]; tot+=d; if (i!=5 && i!=6) busy+=d} printf "busy %.1f%% of the interval\n", 100*busy/tot}' <(head -1 /proc/stat) <(sleep 1; head -1 /proc/stat)
```

## What success looks like

Step 1 prints two `cpu` lines whose numbers differ in the fields that moved  
Step 2 prints `ctxt`, `btime` and `processes`, each with a number  
Step 3 prints one percentage  

The fields in step 1 are user, nice, system, idle, iowait, irq, softirq, steal, guest, guest_nice, in that order, and the fifth and sixth are the waiting ones, which is why the calculation skips them when it counts busy time  
If step 3 prints a number you cannot explain, print both samples side by side and subtract by hand once; after that the command is just the subtraction  

## Mark yourself

<details>
<summary>Answer</summary>

```
head -1 /proc/stat
sleep 1
head -1 /proc/stat
grep -E '^(ctxt|btime|processes)' /proc/stat
```

Real output from the machine I ran it on

```
cpu  239 0 156 92703 246 0 6 42 0 0
cpu  239 0 156 92812 246 0 6 42 0 0
ctxt 140647
btime 1797410251
processes 2126
```

What it proves: the first line of `proc/stat` is a running total of ticks, so the only way to get a rate is two samples, and the other counters count events instead of time  
What differs on your machine: every number, and the processor count if your line has more than one `cpu` row  

</details>
