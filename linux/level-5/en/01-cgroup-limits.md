# 1 What limits your resources is not what the files show

Chapter lab: [01-cgroup-limits-lab.md](01-cgroup-limits-lab.md)  

When you run a process on a server that runs other processes  
the resources you get are not decided by what the whole machine has  

There is a second layer called cgroup  
It counts your usage and it can put a ceiling on it  

The distinction matters  
`free` tells you what the machine holds  
`cgroup` tells you what you are allowed  

## The exercise

### Step 1: Find out which cgroup you are in

```
cat /proc/self/cgroup
```

Real output  

```
0::/
```

The zero means the second version of cgroup  
The empty field after the colons means no device control  
And `/` means this process sits at the root  

What this proves  
The process itself knows where it is  
And this is a file you read, not a hidden setting  

### Step 2: See what that layer supports

```
cat /sys/fs/cgroup/cgroup.controllers
```

Real output  

```
cpuset cpu io memory hugetlb pids misc
```

Every name here is a kind of control  
`cpu` for time  
`memory` for memory  
`io` for disk  
`pids` for process count  

What this proves  
Control is not one thing  
Each kind is counted separately and capped separately  

### Step 3: Read what has been counted for you so far

```
cat /sys/fs/cgroup/cpu.stat
```

Real output  

```
usage_usec 1095130
user_usec 319923
system_usec 775207
nice_usec 32000
nr_periods 0
nr_throttled 0
throttled_usec 0
nr_bursts 0
burst_usec 0
```

The numbers are in microseconds  
`usage_usec` is total processor time  
`user_usec` is time in your own code  
`system_usec` is time in the kernel  
And `nr_throttled` is how many times you were held back  

Here it is zero because no ceiling was set  

What this proves  
Counting happens even with no ceiling  
A ceiling changes a process's behaviour, it does not start the counting  

### Step 4: Tie what the process says to what the cgroup says

```
python3 -c "
b = bytearray(200*1024*1024)
for i in range(0, len(b), 4096): b[i] = 1
print('allocated', len(b)//(1024*1024), 'MiB')
print(open('/sys/fs/cgroup/memory.stat').readline().strip())
print(open('/proc/self/status').read().split('VmRSS:')[1].split(chr(10))[0].strip())
"
```

Real output  

```
allocated 200 MiB
anon 215719936
213268 kB
```

The second line, from the cgroup, reports `anon` at 215719936 bytes  
The third line, from `/proc/self/status`, reports `VmRSS` at 213268 kilobytes  
Both are the same figure to within rounding  

What this proves  
`anon` in `memory.stat` is the same memory the process is holding  
One count, read from two sides  

### Step 5: Look at pressure, not usage

```
for f in cpu memory io; do echo "--$f"; cat /proc/pressure/$f; done
```

Real output  

```
--cpu
some avg10=0.00 avg60=0.02 avg300=0.02 total=280316
full avg10=0.00 avg60=0.00 avg300=0.00 total=0
--memory
some avg10=0.00 avg60=0.00 avg300=0.00 total=0
full avg10=0.00 avg60=0.00 avg300=0.00 total=0
--io
some avg10=0.00 avg60=0.07 avg300=0.08 total=494373
full avg10=0.00 avg60=0.00 avg300=0.00 total=0
```

`some` means at least one process was waiting  
`full` means every process was waiting at the same moment  
`avg10`, `avg60` and `avg300` are the average pressure over the last 10, 60 and 300 seconds  

Here `io` shows pressure in the averages but not at this instant  

What this proves  
Usage alone is not the problem  
The problem is that something is waiting  
And this file measures waiting, not volume  

### Step 6: Read the process's own limits

```
ulimit -a
```

Real output, trimmed  

```
open files                          (-n) 1024
max locked memory           (kbytes, -l) 8192
stack size                  (kbytes, -s) 8192
max user processes                  (-u) 15672
virtual memory              (kbytes, -v) unlimited
```

These limits belong to the process, not the machine  
`open files` at 1024 means this process may hold a thousand files at once  
That ceiling is what closes in on many servers under load  

What this proves  
There are two kinds of ceiling  
One on a single process and one on a group of processes  
And the two are measured with different tools  

### Step 7: Try to set a ceiling yourself

```
mkdir -p /sys/fs/cgroup/demo
```

Real output  

```
mkdir: cannot create directory '/sys/fs/cgroup/demo': Permission denied
```

That directory is readable only  
Creating a new cgroup needs administrative rights on the machine  
And on the machine I ran this on I do not hold them  

What this proves  
Half of this exercise did not run  
What ran was reading and measuring  
Setting a ceiling and watching a process exceed it needs a machine where you are root  

## What changes on your machine

On your own machine with root you can create that directory  
You will then see files such as `memory.max`, `cpu.max` and `pids.max`  
Those files are absent at the root because the root has no ceiling at all  

The numbers will differ because the count started when the machine booted  
And inside a container these numbers describe the container, not the whole machine  
