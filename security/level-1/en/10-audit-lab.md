# Chapter 10 lab: one audit, five readings, five lines

Chapter: [10-audit.md](10-audit.md)  

The lab for chapter 10 alone  
Expected time is twenty minutes  

## What you will do

Run the whole audit on your own machine in one pass: accounts, listeners, the hash file, the set owner programs and the world writable files  
Then write the report as five lines, one per reading, each with its figure  

## What you need

Linux with `getent`, `ss`, `ls`, `find`  
Nothing that needs root  

## Steps

1 Accounts, listeners and the hash file

```
getent passwd | awk -F: '$3>=1000 && $3<65534 {print $1, $7}'
ss -ltn | grep -c LISTEN
ls -l /etc/shadow
```

2 The two lists that matter for the surface

```
find / -perm -4000 -type f 2>/dev/null | wc -l
find / -xdev -perm -0002 -type f 2>/dev/null | wc -l
```

## What success looks like

Step 1 prints the human accounts, the listener count and the hash file's mode  
Step 2 prints two counts, 17 and 0 on the machine I ran this on  

Then write five lines: one account, a count of listeners, a mode, a count of set owner programs, a count of world writable files  
Every line carries a figure and none of them carries an opinion, which is what makes the report usable by someone else  
If one of the five numbers looks wrong to you, that is the one to investigate before you write the report, not after  

## Mark yourself

<details>
<summary>Answer</summary>

```
getent passwd | awk -F: '$3>=1000 && $3<65534 {print $1, $7}'
ss -ltn | grep -c LISTEN
ls -l /etc/shadow
find / -perm -4000 -type f 2>/dev/null | wc -l
find / -xdev -perm -0002 -type f 2>/dev/null | wc -l
```

Real output from the machine I ran it on

```
sandbox /bin/bash
0
-rw-r----- 1 nobody nogroup 894 Dec 16 07:20 /etc/shadow
19
0
```

What it proves: an audit is five readings and five lines, each checkable, and the whole of it takes less time than arguing about one of them  
What differs on your machine: every figure  

</details>
