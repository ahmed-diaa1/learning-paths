# Linux level four

## What you can do at the end of this level

You can measure a machine over time rather than at one instant  
Take a live reading, read the interface counters, and see why the record beats the moment  
Read a process's score at the kernel and know which one it kills when memory runs out  
And protect a service from that kill with a decision you understand, not a guess

Plain Egyptian Arabic in the Arabic tree and this English mirror written as English  
And every command output here is real, from a machine I ran it on

Arabic version: [لينكس المستوى الرابع](https://github.com/ahmed-diaa1/linux-level-four)  

The fourth level after [level three](https://github.com/ahmed-diaa1/linux-level-three-en). That one went into kernel settings and isolation; this one looks at measurement over time and at how the kernel picks the process it kills.  

## Chapters

- 1 [Measuring performance over time](01-sar.md): take a live reading, read the interface counters, and see why the record matters more than the moment
- 2 [Who the kernel kills](02-oom.md): read a process score and understand how to protect a service from the kill

## What this level does not cover yet

Two chapters, fewer than everything before it, and the reason is not that the subject is finished. It is that the tools are not on the machine I run on:  

- the historical `sar` files do not exist here because the collection service is not running, so there is no chapter on reading a full day of record with real output
- `systemd` is not running here, so there is no chapter on the monitoring units it manages
- `perf` and `bpftrace` are not installed and cannot be installed, because this machine has no administrative rights

Two chapters get written when those tools exist: one on reading a full day of record, and one on tracing the kernel with perf or bpftrace.  

## About the output

Every output here is real, from a machine I ran the exercises on. Your numbers will differ.  
