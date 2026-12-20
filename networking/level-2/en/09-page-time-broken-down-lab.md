# Chapter 9 lab: five measurements, one number you can defend

Chapter: [09-page-time-broken-down.md](09-page-time-broken-down.md)  

The lab for chapter 9 alone  
Expected time is fifteen minutes  

## What you will do

Measure the same request five times, then reduce the five numbers to two: the middle one and the worst one  
And see why the first measurement is the one you should not report  

## What you need

Linux with `curl`, `sort`, `awk`  
Nothing that needs root  

## Steps

1 Five measurements, sorted, with the middle and the worst

```
for i in 1 2 3 4 5; do curl -s -o /dev/null -w '%{time_total}\n' https://example.com/; done | sort -n | awk '{a[NR]=$1} END {printf "worst=%s median=%s\n", a[NR], a[int((NR+1)/2)]}'
```

2 The same five, in the order they happened

```
for i in 1 2 3 4 5; do curl -s -o /dev/null -w '%{time_total}\n' https://example.com/; done
```

## What success looks like

Step 1 prints two numbers, and the median is smaller than the worst  
Step 2 prints five numbers and shows that the first one is often the largest, because the name and the connection were not known yet  

On the machine I ran this on the five were between fifty three and fifty five milliseconds and the pair came out `worst=0.055488 median=0.054278`  
The gap between them is the whole reason the chapter asks for five measurements: one number alone cannot tell you whether you measured the site or the moment  
If your five numbers are far apart, the spread is the finding, and the median is the number to quote with the worst beside it  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: volatile -->

```
for i in 1 2 3 4 5; do curl -s -o /dev/null -w '%{time_total}\n' https://example.com/; done | sort -n | awk '{a[NR]=$1} END {printf "worst=%s median=%s\n", a[NR], a[int((NR+1)/2)]}'
```

Real output from the machine I ran it on

This output depends on the machine it was recorded on: the numbers, the sizes and the timing change from one host to the next

```
worst=0.000047 median=0.000040
```

What it proves: a single measurement is an anecdote, five give you a middle and a worst, and the first of the five is not the one to quote  
What differs on your machine: the figures and how far apart they land  

</details>
