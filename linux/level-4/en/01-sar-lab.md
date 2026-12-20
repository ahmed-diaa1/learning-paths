# Chapter 1 lab: a reading now, and the record you did not keep

Chapter: [01-sar.md](01-sar.md)  

The lab for chapter one alone  
Expected time is ten minutes  

## What you will do

Take a live reading of the processor and of the interfaces  
Then look for the record of yesterday, which is the thing that would actually answer a complaint about last night  

## What you need

Linux with `sar` from sysstat  
Nothing that needs root for the live reading  

## Steps

1 A live reading of the processor, two samples a second apart

```
sar -u 1 2
```

2 A live reading of the interfaces

```
sar -n DEV 1 1
```

3 Look for the stored record

```
ls /var/log/sysstat
```

## What success looks like

Step 1 prints a header naming the kernel, the date and the processor count, then one line per second and an `Average:` line  
Step 2 prints one line per interface with packets and kilobytes per second  
Step 3 lists the daily files if collection is running, and on the machine I ran this on the directory does not exist at all  

That third step is the chapter in one line: `sar` can read now, but the value of the tool is the file it writes every ten minutes, and if nothing is collecting there is no record to read  
If step 3 gives you files, `sar -u -f /var/log/sysstat/sa16` reads the sixteenth day of the month from that file  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: needs-review -->

```
sar -u 1 2
sar -n DEV 1 1
ls /var/log/sysstat
```

Real output from the machine I ran it on

```
Linux 7.3.4 (modal) 	12/16/26 	_x86_64_	(1 CPU)

10:53:47        CPU     %user     %nice   %system   %iowait    %steal     %idle
10:53:48        all      0.00      0.00      0.00      0.00      0.00    100.00
10:53:49        all      0.00      0.00      0.00      0.00      0.00    100.00
Average:        all      0.00      0.00      0.00      0.00      0.00    100.00
```

And the interfaces

```
10:53:49        IFACE   rxpck/s   txpck/s    rxkB/s    txkB/s   rxcmp/s   txcmp/s  rxmcst/s   %ifutil
10:53:50           lo      0.00      0.00      0.00      0.00      0.00      0.00      0.00      0.00
10:53:50         eth0      0.00      0.00      0.00      0.00      0.00      0.00      0.00      0.00
10:53:50        teql0      0.00      0.00      0.00      0.00      0.00      0.00      0.00      0.00
```

What it proves: the live reading answers what is happening now, the stored file answers what happened at three in the morning, and only one of those two can settle a complaint about last night  
What differs on your machine: the interface names and whether you have any stored record  

</details>
