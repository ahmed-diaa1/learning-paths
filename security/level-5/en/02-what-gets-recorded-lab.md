# Chapter 2 lab: a record that exists, a record that is empty, a record that is absent

Chapter: [02-what-gets-recorded.md](02-what-gets-recorded.md)  

The lab for chapter 2 alone  
Expected time is fifteen minutes  

## What you will do

Look for three different kinds of record on your machine and tell them apart: a log file, a record that has nothing in it yet, and a tool whose record does not exist at all  

## What you need

Linux with `ls`, `wc`, `journalctl`  
Nothing that needs root  

## Steps

1 What log files exist

```
ls /var/log | head -6
```

2 How much is in one of them

```
wc -l /var/log/dpkg.log
```

3 A record that depends on a service

```
journalctl -n 2 2>&1 | head -2
```

## What success looks like

Step 1 prints file names, and the names tell you which service writes each one  
Step 2 prints a line count for a file that does exist  
Step 3 either prints the last two entries or says it cannot reach the journal  

On the machine I ran this on step 3 said `No journal files were found` and then `-- No entries --`, which is a record that exists as a service and has nothing in it here  
The three states are the lesson: a file with lines, a service with no entries, and a question you cannot answer at all are three different answers and only one of them means nothing happened  
If your `/var/log/auth.log` is missing, authentication is recorded somewhere else or not at all, and that is worth finding out before an incident rather than during one  

## Mark yourself

<details>
<summary>Answer</summary>

```
ls /var/log | head -6
wc -l /var/log/dpkg.log
journalctl -n 2 2>&1 | head -2
```

Real output from the machine I ran it on

This output depends on the machine it was recorded on: the numbers, the sizes and the timing change from one host to the next

```
alternatives.log
apt
bootstrap.log
btmp
dpkg.log
faillog
13274 /var/log/dpkg.log
No journal files were found.
-- No entries --
```

What it proves: whether something is recorded is a question with three answers, and only one of them is silence  
What differs on your machine: which files exist, the line count, and whether the journal answers  

</details>
