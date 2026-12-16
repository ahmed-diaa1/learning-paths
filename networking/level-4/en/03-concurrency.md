# 3 Concurrency: ten requests at once

Chapter lab: [03-concurrency-lab.md](03-concurrency-lab.md)  

One question measures something important. When a page carries ten images, does the client ask for them one after another or together? The difference shows in the total time.  

## The lab

### Step 1: measure sequential requests

```
for i in $(seq 1 10); do curl -s -o /dev/null https://example.com; done
```

What this proves: each request waits for the one before it, and the total is the sum of ten request times.  

### Step 2: measure the same requests together

```
time (for i in $(seq 1 10); do curl -s -o /dev/null https://example.com & done; wait) 2>&1 | tail -3
```

The `&` runs each request in the background and `wait` waits for all of them.  

Real output:  

```
real	0m0.498s
user	0m0.447s
sys	0m0.028s
```

What this proves: ten requests finished in half a second, less than the sum of ten sequential ones, so they ran at the same time.  

Note `user` on the second line: that is CPU time and it is close to the total, so the machine was genuinely working on these requests.  

### Step 3: understand concurrency against parallelism

Concurrency is several things happening in the same period, and parallelism is several things happening at the same instant on several CPUs.  

The difference matters because a machine with one CPU can run many concurrent requests, since it spends most of its time waiting on the network rather than the CPU.  

What this proves: a server handling many requests does not need many CPUs, it needs a good network and enough memory.  

### Step 4: know that too much concurrency breaks things

Every connection takes memory and an entry in the file table, and beyond the limit you saw in the second level you get `Too many open files`.  

What this proves: the time concurrency wins is paid for in another resource, and whoever measures has to know the limits.  

## Wrong ideas

Concurrency means speed. Concurrency means things happen together, and speed is measured as things per second.  

Finishing in half a second means every request was fast. The total says nothing about a single request, and whoever measures has to measure both.  

## What will differ on your machine

The total time and the CPU count. What stays is measuring both cases and comparing.  

## Something that makes a difference

When a page is slow, measure one request alone first. If a single request is fast then the problem is the number of requests and their concurrency, not the server.  
