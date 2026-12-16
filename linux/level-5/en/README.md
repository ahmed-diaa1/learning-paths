# Linux level five

## What you can do at the end of this level

You can find what actually limits your resources when the files say one thing and the machine does another  
Read the cgroup layer, tie a process's memory to the group's own count, and read the pressure figures  
Reach the open file limit yourself, see where the failure lands, and tell soft from hard  
Read the kill score and tell a ceiling that was set from a machine that is full  
Measure a write with the cache and without it, then read the kernel counters  
Read a running process from inside without extra tools  
And tell the machine clock from the timezone and read the boot instant

Plain Egyptian Arabic in the Arabic tree and this English mirror written as English  
And every command output here is real, from a machine I ran it on

This is level five, after [level four](../level-4/en/README.md)  
That one read the machine's own files and sessions  
This one goes to the layer that decides how much of the machine you are allowed to use  

Plain Egyptian Arabic for the original, technical terms in English as an engineer says them  
Every command output here is real, from a machine I ran it on  

## Chapters

- 1 [What limits your resources is not what the files show](01-cgroup-limits.md): read the cgroup layer, tie process memory to the group's own count, read pressure, and see where the ceiling could not be set
- 2 [The open file limit when it closes in on you](02-open-file-limit.md): reach the limit yourself, watch what the failure hits, and tell the soft and hard limits apart
- 3 [When memory runs out](03-memory-running-out.md): read the kill score and tell a ceiling apart from a full machine
- 4 [Disk, cache, and the difference that misleads](04-disk-and-cache.md): measure a write with the cache and without it, then read the kernel counters
- 5 [Read a running process from inside](05-read-a-process.md): read state, open files and limits straight from the process directory
- 6 [Where the time comes from](06-where-time-comes-from.md): tell the machine clock apart from the timezone and read the boot instant

## Level status

This level holds six finished chapters, all built on real output  
The first chapter states plainly that half its exercise did not run, because creating a cgroup needs administrative rights  

What this level does not cover  
a real out-of-memory kill, because it takes the whole machine down  
and changing kernel settings, because that needs root


## About the output

Every command output above is real, from a machine I ran the exercises on  
Your numbers will differ  
