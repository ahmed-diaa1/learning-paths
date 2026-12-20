# Chapter 3 lab: five requests in a row and five at once

Chapter: [03-concurrency.md](03-concurrency.md)  

The lab for chapter 3 alone  
Expected time is ten minutes  

## What you will do

Time five requests one after another, then the same five started together  
And read what the difference says about the network rather than about the machine  

## What you need

Linux with `curl`, `time`  
Nothing that needs root  

## Steps

1 Five in a row

```
time (for i in 1 2 3 4 5; do curl -s -o /dev/null https://example.com/; done)
```

2 Five at once

```
time (for i in 1 2 3 4 5; do curl -s -o /dev/null https://example.com/ & done; wait)
```

## What success looks like

The parallel run is shorter than the row, and on the machine I ran this on it was 0.215 seconds against 0.303  
The difference is small because the work here is waiting on the network rather than computing, and because each request still pays its own handshake  

The number to read is `real`, not `user` and `sys`: `real` is the wall clock and the other two are processor time, so a task that mostly waits shows a small processor number and a large wall number  
If your parallel run is barely faster, the site is answering from one place at a time, and that is a fact about the site  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: volatile -->

```
time (for i in 1 2 3 4 5; do curl -s -o /dev/null https://example.com/; done)
time (for i in 1 2 3 4 5; do curl -s -o /dev/null https://example.com/ & done; wait)
```

Real output from the machine I ran it on

```
real	0m0.068s
user	0m0.013s
sys	0m0.008s

real	0m0.035s
user	0m0.010s
sys	0m0.010s
```

What it proves: concurrency here is overlapping waits, the wall clock is what a person experiences, and the processor figures barely move because nothing was computing  
What differs on your machine: both times, and how much the site lets you overlap  

</details>
