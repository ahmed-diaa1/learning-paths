# Chapter 6 lab: the clock, the zone, and the instant the machine woke

Chapter: [06-where-time-comes-from.md](06-where-time-comes-from.md)  

The lab for chapter six alone  
Expected time is ten minutes  

## What you will do

Read the same instant in two zones  
Read how long the machine has been up  
And read the moment it booted, as a number you can turn into a date  

## What you need

Linux with `date`, `cat`, `grep`  
Nothing that needs root  

## Steps

1 The same instant, local and UTC

```
date
date -u
```

2 How long the machine has been up

```
cat /proc/uptime
```

3 The boot instant as a number

```
grep btime /proc/stat
```

4 The zone the machine thinks it is in

```
cat /etc/timezone
date +%Z
```

## What success looks like

Step 1 prints the same moment twice, with different clock readings and different zone letters  
Step 2 prints two numbers: seconds since boot, and seconds the machine has been idle across all processors  
Step 3 prints `btime` and a number of seconds since 1970  
Step 4 prints the zone file and the abbreviation your shell is using, and on the machine I ran this on they disagree: the file says `Etc/UTC` and `date` prints `EET`  

That disagreement is the chapter's whole subject: the clock is one number, the zone is a label applied when it is printed, and the label can come from the environment rather than from the file  
If your two lines agree, the shell is reading the zone from the file, and that is the ordinary case  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: volatile -->

```
date; date -u
cat /proc/uptime
grep btime /proc/stat
cat /etc/timezone; date +%Z
```

Real output from the machine I ran it on

```
Sun Dec 20 22:05:54 EET 2026
Sun Dec 20 20:05:54 UTC 2026
107.57 48.13
btime 1797797047
Etc/UTC
EET
```

What it proves: the instant is a number, the zone is how it is written, uptime and boot time come from the kernel rather than from a file someone wrote, and the label can be set from outside the file  
What differs on your machine: the zone, the times, and the uptime  

</details>
