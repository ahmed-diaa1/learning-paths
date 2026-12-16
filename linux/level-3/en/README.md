# Linux level three

## What you can do at the end of this level

You can open the kernel itself and see what is set from files  
Read a kernel setting and tell the one that lasts the session from the one that lasts past the reboot  
Compute a process's share of the CPU from proc stat and read the context switches  
See the namespaces inside a process and know the difference from a virtual machine  
Confirm the system files are the ones that were installed, and know the limits of that check  
And see for yourself that a setting changed without a file does not survive

Plain Egyptian Arabic in the Arabic tree and this English mirror written as English  
And every command output here is real, from a machine I ran it on

Arabic version: [لينكس المستوى التالت](https://github.com/ahmed-diaa1/linux-level-three)  

The third level after [level two](https://github.com/ahmed-diaa1/linux-level-two-en). That one read the numbers from outside; this one goes into kernel settings, isolation and package integrity.  

## Chapters

- 1 [The kernel, tuned from files](01-sysctl.md): read kernel settings and know the difference between the moment and permanence
- 2 [The numbers in proc stat](02-procstat.md): compute the CPU shares and read context switches
- 3 [Isolation: containers from the inside](03-namespaces.md): see the namespaces and know the difference from a virtual machine
- 4 [Packages from the inside](04-packages-inside.md): verify system files and know the limits of that check

## Chapter labs

Every chapter has a lab of its own in the same folder: the commands, the output, and what to do when your output differs

- [Chapter 1 lab: a setting, the file behind it, and what survives](01-sysctl-lab.md)
- [Chapter 2 lab: the numbers in proc stat, read as numbers](02-procstat-lab.md)
- [Chapter 3 lab: the same machine seen from inside a namespace](03-namespaces-lab.md)
- [Chapter 4 lab: is this file the one that was installed](04-packages-inside-lab.md)

## How to use it

Read the whole chapter before the lab. Every lab is written out in full with the command, the output and what that output proves, and anything that could not run in my environment says so.  

## About the output

Every output here is real, from a machine I ran the exercises on, and the failure outputs are there as they came because the failure is a lesson: `apt-get check` refused for permissions, and `dpkg -S` finding no record of the file.  
