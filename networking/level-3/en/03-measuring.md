# 3 Repeated measurement: one number lies

Chapter lab: [03-measuring-lab.md](03-measuring-lab.md)  

One measurement is not evidence. The internet changes from second to second, and the number you see once can be much better or much worse than the truth.  

Which is why a proper measurement repeats and summarises, and the summary that matters is not the average. It is the median and the worst case.  

## Why the average lies

Ten readings, nine of them 60 ms and one 900 ms. The average comes out at 144 ms, a number that never happened once.  

The median is 60, which describes most of the cases, and the worst case is 900, which is what the user feels.  

## The lab

### Step 1: take ten readings

```
for i in $(seq 1 10); do curl -s -o /dev/null -w '%{time_total}\n' https://example.com; done
```

`for` repeats the command ten times, printing the total time each time.  

What this proves: the numbers are not fixed, and reading all ten shows a spread between the first and the last.  

### Step 2: summarise them in one line

```
for i in $(seq 1 10); do curl -s -o /dev/null -w '%{time_total}\n' https://example.com; done | sort -n | awk '{a[NR]=$1} END {print "min="a[1], "median="a[int((NR+1)/2)], "max="a[NR], "n="NR}'
```

`sort -n` sorts numerically, and `awk` keeps the values in an array and prints the first, the middle and the last.  

Real output:  

```
min=0.059299 median=0.060152 max=0.062258 n=10
```

What this proves: the gap between fastest and slowest here is 3 ms, so the connection is steady in that window.  

A `max` five times the median means something happens sometimes and not always, which is the hardest kind to diagnose because it happens while someone else is looking.  

### Step 3: repeat the measurement on another path

```
for i in $(seq 1 5); do curl -sk -o /dev/null -w 'ip=%{time_total}\n' https://1.1.1.1; done
```

What this proves: measuring two destinations the same way lets the difference between the medians tell you which is actually nearer, and the difference in worst case tell you which is less steady.  

### Step 4: know when the number lies for reasons that are not the network

A busy machine makes the measurement worse than the network, so read `load average` and `vmstat` alongside it.  

What this proves: measuring from a busy machine measures the machine, not the network, and whoever measures has to confirm the machine is idle.  

## Wrong ideas

The average is the number to rely on. The average is pulled by outliers, and the median and worst case describe what the user feels more accurately.  

One accurate measurement is enough. Accuracy is not the problem, the network changing is.  

## What will differ on your machine

All the numbers. What stays is the method: ten readings and a summary of three numbers.  

## Something that makes a difference

When someone says the internet is bad sometimes, ask for ten readings rather than one. The gap between the median and the worst case says whether the problem is occasional or constant.  
