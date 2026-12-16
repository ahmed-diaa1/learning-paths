# 1 Measuring performance over time

Chapter lab: [01-sar-lab.md](01-sar-lab.md)  

The second level measured a moment. The real question is what happens across a day.  

The tool that answers that is `sar`, and it reads from files collected automatically at intervals.  

## Why one moment is not enough

When someone says the machine is slow after noon, a measurement taken now will not show it.  

What you need is a record: a reading saved every ten minutes, and then you read the record and find the hour where the number moved.  

## The lab

### Step 1: take a live reading

```
sar 1 1 | tail -4
```

The first number is the interval in seconds and the second is the count of readings.  

Real output:  

```
08:34:42        CPU     %user     %nice   %system   %iowait    %steal     %idle
08:34:43        all      0.00      0.00      0.00      0.00      0.00    100.00
Average:        all      0.00      0.00      0.00      0.00      0.00    100.00
```

What this proves: the live reading gives the same columns as `/proc/stat` in a tidier shape, and the last line is the average.  

### Step 2: read the interface counters from the original file

```
cat /proc/net/dev | head -4
```

Real output:  

```
Inter-|   Receive                                                |  Transmit
 face |bytes    packets errs drop fifo frame compressed multicast|bytes    packets errs drop fifo colls carrier compressed
    lo:       0       0    0    0    0     0          0         0        0       0    0    0     0       0          0
  eth0: 2400285   11298    0    0    0     0          0         0   639813    2677    0    0    0     0       0          0
```

What this proves: the numbers `ip -s link` shows live here too, and `errs` and `drop` are zero. If they climb over time the problem is the interface.  

### Step 3: see the connection table from the file

```
head -3 /proc/net/tcp
```

Real output:  

```
  sl  local_address rem_address   st tx_queue rx_queue tr tm->when retrnsmt   uid  timeout inode
```

The header line only, meaning no TCP connection exists on this address at this moment.  

What this proves: `ss` reads from here, and the difference is that the file shows addresses in hex rather than names.  

### Step 4: know that some files collect themselves

`sar` reads from `/var/log/sysstat` or `/var/log/sa`, and those files are collected every ten minutes when the service runs.  

What this proves: real monitoring is not a tool you open, it is a file collected and read later. With no files there is no record, and what was never recorded does not exist when you need it.  

## Wrong ideas

`top` is enough for monitoring. `top` measures the moment, and the moment you are in is not the problem someone is complaining about.  

The files collect themselves always. It takes a running service and disk space, and when the service stops there is no record and nobody notices.  

## What will differ on your machine

The numbers and the file names. What stays is recording and comparing.  

## Something that makes a difference

Before investigating slowness at a particular time, confirm a record covers that time. If none exists, the first step is turning the collection on, before anything else.  
