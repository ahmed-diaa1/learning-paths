# Linux level two

## What you can do at the end of this level

You can read a machine from the inside and tell a CPU problem from a disk problem from a memory problem  
Read the kernel version, the boot log and the mount options  
Tell free from available, read RSS and PSI, and know when swap is the problem  
Read a process directory in proc and find its limits and its group  
Find a deleted file that is still open and still holding space  
Read load average correctly and tell r, b and wa apart  
Split time into real time and CPU time  
See a service that comes up without systemd  
Read file descriptors and the numbers every process talks through  
And read the signal that killed a process and the exit code it left behind

Plain Egyptian Arabic in the Arabic tree and this English mirror written as English  
And every command output here is real, from a machine I ran it on

Arabic version: [لينكس المستوى التاني](https://github.com/ahmed-diaa1/linux-level-two)  

The second level after [linux from zero](https://github.com/ahmed-diaa1/linux-from-zero). That one taught you to move around the system; this one goes into the kernel, memory, disk and the numbers that move.  

## Who this is for

Someone who finished the first level or has the same background: they can move in a terminal and know what a process, a permission and a mount are, and they want the mechanism underneath the commands they type.  

## Chapter shape

Every chapter opens with a situation from real work  
Then the command and its real output  
Then what that output proves and what it does not  
Then the case where the same command lies  
And it closes with an exercise whose answer sits hidden underneath  

## Chapters

- 1 [The kernel and the hardware](01-kernel.md): read the kernel version, the boot log, the mount options and the CPU count
- 2 [Memory](02-memory.md): tell free from available, read RSS and PSI, and know when swap is a problem
- 3 [A process from the inside](03-proc.md): read a process directory in proc and find its limits and its group
- 4 [Storage from the inside](04-storage-deep.md): read the mount options, measure disk activity, and find a deleted file still open
- 5 [High load](05-load.md): read load average correctly, read r, b and wa, and see what a program calls with strace
- 6 [Real time and processor time](06-real-time-vs-cpu-time.md): tell the wall clock from the work done, and read both for one process
- 7 [Services that start themselves without systemd](07-services-without-systemd.md): run a service from a pid file and find the weakness in that file
- 8 [One core and the parallelism that saves nothing](08-one-core-parallelism.md): run four jobs in a row and four at once on one processor
- 9 [The numbers every process talks through](09-file-descriptors.md): read 0, 1 and 2, open a fourth yourself, and read the limit
- 10 [Signals and exit codes](10-signals-and-exit-codes.md): catch a signal, refuse the one that cannot be caught, and read what the process left behind

## Chapter labs

Every chapter has a lab of its own in the same folder: the commands, the output, and what to do when your output differs

- [Chapter 1 lab: the kernel tells you what it is running on](01-kernel-lab.md)
- [Chapter 2 lab: the memory is free and the machine still kills processes](02-memory-lab.md)
- [Chapter 3 lab: read one process out of proc](03-proc-lab.md)
- [Chapter 4 lab: the mount options decide before the permissions do](04-storage-deep-lab.md)
- [Chapter 5 lab: the load number is high and nothing is working](05-load-lab.md)
- [Chapter 6 lab: one second of wall clock and one second of processor](06-real-time-vs-cpu-time-lab.md)
- [Chapter 7 lab: a service that comes up without systemd](07-services-without-systemd-lab.md)
- [Chapter 8 lab: four jobs on one processor](08-one-core-parallelism-lab.md)
- [Chapter 9 lab: the three numbers every process starts with](09-file-descriptors-lab.md)
- [Chapter 10 lab: what a process leaves behind when it ends](10-signals-and-exit-codes-lab.md)

## The lab

- [Level two lab: a job that falls over every night](lab-01-the-crashing-job.md): four measurements and a three line answer

## How to use it

Read the whole chapter before the lab. Every lab is written out in full: the command, the output, and what that output proves. Where something could not run in my environment the chapter says so, and the real failure output is there too.  

## About the output

Every output here is real, from a machine I ran the exercises on. Your numbers will differ because your hardware differs, and what matters is the shape of the output and the meaning of each column, not that the numbers match.  

## After this level

Finish the five chapters and you can read a machine from the inside, and tell a CPU problem from a disk problem from a memory problem, which is what separates someone who reboots from someone who understands.  
