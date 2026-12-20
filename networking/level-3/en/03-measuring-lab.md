# Chapter 3 lab: one number lies, five numbers do not

Chapter: [03-measuring.md](03-measuring.md)  

The lab for chapter 3 alone  
Expected time is fifteen minutes  

## What you will do

Measure the same request five times and reduce the five to a median and a worst case  
Then look at the five in the order they happened, which is the view that shows the first measurement is not like the others  

## What you need

Linux with `curl`, `sort`, `awk`  
Nothing that needs root  

## Steps

1 The five, reduced

```
for i in 1 2 3 4 5; do curl -s -o /dev/null -w '%{time_total}\n' https://example.com/; done | sort -n | awk '{a[NR]=$1} END {printf "worst=%s median=%s\n", a[NR], a[int((NR+1)/2)]}'
```

2 The five, in order

```
for i in 1 2 3 4 5; do curl -s -o /dev/null -w '%{time_total}\n' https://example.com/; done
```

## What success looks like

Step 1 prints two numbers, and on the machine I ran this on they were `worst=0.055488` and `median=0.054278`  
Step 2 prints five numbers and the first is usually the largest, because the name and the connection were cold  

The median is the number you quote and the worst is the number you also quote, because one alone hides the other  
If your five are spread widely, that spread is the finding, and a single measurement of the same site would have picked one of them at random  
If your first number is not the largest, your resolver or your client kept a connection open between runs, and that is worth knowing  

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
worst=0.000049 median=0.000046
```

What it proves: a measurement is a sample, five samples give a middle and a worst, and the reduction is a command rather than a feeling  
What differs on your machine: the figures and the spread  

</details>
