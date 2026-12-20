# Chapter 2 lab: a large log turned into one number

Chapter: [02-logs-fast.md](02-logs-fast.md)  

The lab for chapter 2 alone  
Expected time is fifteen minutes  

## What you will do

Take a real log from your machine, ask it one specific question, and answer with a number  
Then read the last line that answers it, so the number has a witness  

## What you need

Linux with `grep`, `wc`, `tail`, `ls`  
Nothing that needs root  

## Steps

1 How big is the log

```
ls -l /var/log/dpkg.log
```

2 One question, one number

```
grep -c 'status installed' /var/log/dpkg.log
```

3 The last line that answers it

```
grep 'status installed' /var/log/dpkg.log | tail -1
```

## What success looks like

Step 1 prints the size of the file in bytes  
Step 2 prints a count, 1779 on the machine I ran this on, for a file of about 951 kilobytes  
Step 3 prints one line, the most recent installation the package manager recorded  

The question in step 2 is narrow on purpose: not how many packages are installed, but how many times the log recorded an installation, which is a fact the log can settle  
If step 2 prints `0`, the phrase is not in that log on your machine, and `grep -c 'installed'` is the wider question to ask next  

## Mark yourself

<details>
<summary>Answer</summary>

```
ls -l /var/log/dpkg.log
grep -c 'status installed' /var/log/dpkg.log
grep 'status installed' /var/log/dpkg.log | tail -1
```

Real output from the machine I ran it on

This output depends on the machine it was recorded on: the numbers, the sizes and the timing change from one host to the next

```
-rw-r--r-- 1 nobody nogroup 951276 Dec 12 05:07 /var/log/dpkg.log
1779
2026-12-12 03:07:56 status installed man-db:amd64 2.10.2-1
```

What it proves: a log is a file you can ask a narrow question, the answer is a number, and the last matching line is the witness for it  
What differs on your machine: the size, the count and the last line  

</details>
