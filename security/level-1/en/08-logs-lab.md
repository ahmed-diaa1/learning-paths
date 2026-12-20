# Chapter 8 lab: what gets written down, and who was here

Chapter: [08-logs.md](08-logs.md)  

The lab for chapter 8 alone  
Expected time is fifteen minutes  

## What you will do

List the log files your machine actually has  
Ask who is logged in now, and who logged in before  
And see the difference between a file that records events and a file that records sessions  

## What you need

Linux with `ls`, `who`, `last`  
Nothing that needs root  

## Steps

1 What log files exist

```
ls /var/log | head -6
```

2 Who is here now

```
who
```

3 Who was here before

```
last -n 3 2>&1 | head -4
```

## What success looks like

Step 1 prints the files and directories under `/var/log`  
Step 2 prints one line per logged in user, and prints nothing when nobody is logged in through a terminal  
Step 3 prints the last few sessions from the `wtmp` record, or says where the record begins  

On the machine I ran this on `who` printed nothing, because there is no interactive session, and `last` said `wtmp begins` with a date, which is the record telling you how far back it goes  
The date in that line is the answer to a question people forget to ask: your record does not go back further than that  
If step 3 prints `wtmp begins` with today's date, the machine was installed today and there is no history to read  

## Mark yourself

<details>
<summary>Answer</summary>

```
ls /var/log | head -6
who
last -n 3 2>&1 | head -4
```

Real output from the machine I ran it on

```
alternatives.log
apt
bootstrap.log
btmp
dpkg.log
faillog

wtmp begins Wed Dec 16 07:23:03 2026
```

What it proves: a log is a file that exists or does not, `who` reads the current state and `last` reads a record, and the record has a beginning you can read  
What differs on your machine: which files exist and how far back the record goes  

</details>
