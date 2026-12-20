# Chapter 2 lab: who is here now, and who was here before

Chapter: [02-sessions.md](02-sessions.md)  

The lab for chapter 2 alone  
Expected time is fifteen minutes  

## What you will do

Ask three separate questions and see that they have three separate answers: who has a terminal now, what processes belong to people, and who logged in before  

## What you need

Linux with `who`, `ps`, `last`  
Nothing that needs root  

## Steps

1 Who has a terminal now

```
who
```

2 What sessions exist as processes

```
ps -eo user,tty,cmd | head -5
```

3 Who logged in before

```
last -n 3 2>&1 | head -4
```

## What success looks like

Step 1 prints nothing when nobody is logged in through a terminal, which is the case on the machine I ran this on  
Step 2 prints processes with `?` in the terminal column, which means they belong to no terminal at all  
Step 3 prints the session record and where it begins  

The three answers differ because they answer different questions: a terminal session, a process, and a record of a login  
A process with `?` as its terminal is one a person did not start from a terminal, and that is exactly the case worth looking at when you ask who is on the machine  
If step 2 shows a `tty` or `pts` value, someone has a real interactive session and step 1 should have shown it too  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: not-reproducible -->

```
who
ps -eo user,tty,cmd | head -5
last -n 3 2>&1 | head -4
```

Real output from the machine I ran it on

```
USER     TT       CMD
sandbox  ?        bwrap --unshare-all --die-with-parent --ro-bind / / --bind /home/sandbox/labcheck-gpuiodqc/tmp /tmp --dev /dev --proc /proc --bind /home/sandbox/labcheck-gpuiodqc /home/sandbox/labcheck-gpuiodqc --chdir /home/sandbox/labcheck-gpuiodqc bash --noprofile --norc -s
sandbox  ?        bash --noprofile --norc -s
sandbox  ?        ps -eo user,tty,cmd
sandbox  ?        head -5

wtmp begins Wed Dec 16 07:23:03 2026
```

What it proves: nobody logged in, every process has no terminal, and the record of logins has a beginning you can read  
What differs on your machine: whether anyone is logged in, and what the process list shows  

</details>
