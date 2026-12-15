# Linux level six

This is level six, after [level five](../level-5/en/README.md)  
That one read limits and state  
This one measures time itself and separates its kinds  

Plain Egyptian Arabic for the original, technical terms in English as an engineer says them  
Every command output here is real, from a machine I ran it on  

## Chapters

- 1 [Real time and processor time](01-real-time-vs-cpu-time.md): tell elapsed time from processor time and read the kernel counters
- 2 [Services that start themselves without systemd](02-services-without-systemd.md): find what runs on its own in the scheduling directories and the old scripts
- 3 [One core and the parallelism that saves nothing](03-one-core-parallelism.md): time two processes at once and see what parallelism depends on
- 4 [The numbers every process talks through](04-file-descriptors.md): open a number yourself, write into it, and understand pipes and the reserved ones
- 5 [Signals and exit codes](05-signals-and-exit-codes.md): send two signals, see the difference in the code, and handle one yourself

## Level status

This level is still being written  
Chapter one is finished on real output  

Coming next  
a chapter on cores and distribution when there is more than one  
a chapter on services that start themselves without `systemd`  

## About the output

Every command output above is real, from a machine I ran the exercises on  
Your numbers will differ  
