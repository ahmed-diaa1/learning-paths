# 3 When memory runs out

Chapter lab: [03-memory-running-out-lab.md](03-memory-running-out-lab.md)  

When memory nears exhaustion the kernel picks a process to kill  
And the choice is not random  
Every process carries a number saying how likely it is to be chosen  

You can read that number  
And you can stop your process from being the victim  

This chapter reads the number and shows the orderly failure that happens before the kernel steps in  

## The exercise

### Step 1: Read the process's number

```
cat /proc/self/oom_score /proc/self/oom_score_adj
```

Real output  

```
666
0
```

The first number is the score the kernel ranks by  
The second is the adjustment you set  
Zero here means no adjustment  

What this proves  
The decision is not hidden  
It is a number in a file computed from the process's usage  

### Step 2: See the usage behind that number

```
grep -E 'MemTotal|MemAvailable' /proc/meminfo
```

Real output  

```
MemTotal:        2041292 kB
MemAvailable:    1729180 kB
```

The machine holds about 2 GB  
1.7 GB of it available  

What this proves  
The difference between the two is what is in use now  
And the score is built on that size  

### Step 3: Look at the kernel's memory counters

```
cat /sys/fs/cgroup/memory.events
```

Real output  

```
cat: /sys/fs/cgroup/memory.events: No such file or directory
```

That file counts how often memory reached its ceiling  
And it does not exist at the root  

What this proves  
Pressure counters belong to a ceiling  
With no ceiling there are no counters  

### Step 4: Set a ceiling on the process yourself

```
python3 -c "
import resource
resource.setrlimit(resource.RLIMIT_AS, (300*1024*1024, 300*1024*1024))
try:
    b = bytearray(600*1024*1024)
    print('allocated', len(b))
except MemoryError as e:
    print('MemoryError at 600 MiB with a 300 MiB address limit')
"
```

`RLIMIT_AS` caps how much address space the process may reserve  
And the code asks for twice that cap  

Real output  

```
MemoryError at 600 MiB with a 300 MiB address limit
```

The failure came from the process itself as an ordinary exception  
Not from the kernel as a kill  

What this proves  
An orderly failure is cheaper than a kill  
The process knew the request was too large and refused it before the kernel had to act  

### Step 5: The difference between a ceiling and a full machine

With a ceiling in place the process fails on the request  
Without one, and with the machine full, the kernel picks a victim  

The picking uses the numbers from step one  
And the process with the highest score is killed first  

What this proves  
`oom_score_adj` is a real tool  
If you hold a process you care about, lowering its number helps it survive  

### Step 6: Why the real kill was not run

A real kill needs the whole memory consumed  
That would kill any process on the machine, possibly the shell running the exercise  

So this exercise stopped at the orderly failure  
And what did not run is stated here plainly  

What this proves  
A chapter that tells you what it did not do is worth more than one claiming it did everything  

## What changes on your machine

`oom_score` moves with the process's usage  
`oom_score_adj` runs from -1000 to 1000  
A value of -1000 means this process is never killed  
And the files under `/sys/fs/cgroup` differ by kernel version and container setup  
