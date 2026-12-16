# 2 The numbers in proc stat

Chapter lab: [02-procstat-lab.md](02-procstat-lab.md)  

One line in `/proc/stat` holds all CPU time split by type, and what separates a busy machine from an idle one is the share of one of those types.  

## The lines that matter

| Line | What it holds |
|---|---|
| `cpu` | CPU time split by type |
| `intr` | interrupt count |
| `ctxt` | context switch count |

The columns of the `cpu` line, in order: user time, system time, wait on disk, and idle time.  

## The lab

### Step 1: read the CPU line

```
head -2 /proc/stat
```

Real output:  

```
cpu  115 4 85 19851 60 0 5 5 0 0
cpu0 115 4 85 19851 60 0 5 5 0 0
```

The first line is the whole CPU and the second is one core.  

What this proves: the numbers are cumulative since boot, and the difference between two readings is what matters, not the value itself.  

### Step 2: compute the shares

```
awk '/^cpu /{u=$2; s=$4; i=$5; w=$6; t=u+s+i+w; printf "user=%.1f%% sys=%.1f%% idle=%.1f%% iowait=%.1f%%\n", u*100/t, s*100/t, i*100/t, w*100/t}' /proc/stat
```

Real output:  

```
user=0.4% sys=0.3% idle=99.0% iowait=0.2%
```

What this proves: the machine is essentially idle and disk waiting is a fifth of a percent.  

An `iowait` above 20 means the problem is the disk, and a high `sys` means work inside the kernel itself, such as heavy network traffic or many processes.  

### Step 3: read context switches

```
grep ctxt /proc/stat
sleep 3
grep ctxt /proc/stat
```

Real output:  

```
ctxt 66245
ctxt 66691
```

The difference is 446 switches in three seconds, about 150 per second.  

What this proves: the number climbs constantly, and the difference divided by the seconds is the rate.  

A very high rate with a low load means processes are being swapped quickly without real work, which happens with programs that spin instead of waiting for an event.  

## Wrong ideas

High `idle` means the machine is doing nothing. `idle` means the CPU is free, and the machine can be busy on the disk or the network with an idle CPU.  

These numbers measure performance. They measure time, not speed, and speed is measured with something else, like request time.  

## What will differ on your machine

The numbers. What stays is reading the difference and the share.  

## Something that makes a difference

`/proc/stat` exists on every Linux, and every monitoring tool reads from it in the end, so whoever can read it understands a machine without installing anything.  
