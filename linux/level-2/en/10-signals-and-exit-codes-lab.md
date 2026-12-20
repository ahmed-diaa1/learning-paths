# Chapter 10 lab: what a process leaves behind when it ends

Chapter: [10-signals-and-exit-codes.md](10-signals-and-exit-codes.md)  

The lab for chapter ten alone  
Expected time is fifteen minutes  

## What you will do

Read the list of signals  
Catch one in a script and answer it politely  
Then read the numbers a killed process leaves behind and the number a clean exit leaves  

## What you need

Linux with `kill`, `sh`, `wait`  
Nothing that needs root  

## Steps

1 Read the signals the machine knows

```
kill -l | head -3
```

2 Write a script that catches the terminate signal

```
printf '#!/bin/sh\ntrap "echo caught TERM; exit 0" TERM\nsleep 5 &\nwait\n' > /tmp/lab/trap.sh
sh /tmp/lab/trap.sh &
T=$!
sleep 1
kill -TERM $T
wait $T
echo "exit=$?"
```

3 Compare with a process that is killed without being able to catch it

```
sh -c 'sleep 30 & p=$!; kill -9 "$p"; wait "$p"; echo "exit=$?"'
```

## What success looks like

Step 1 prints the numbered list of signal names, several per line  
Step 2 prints `caught TERM` and then `exit=0`, because the script chose its own ending  
Step 3 prints `exit=137`, which is 128 plus 9, the number of the signal that could not be caught  

If step 2 prints no `caught TERM`, the signal arrived before the trap was set, and adding to the sleep before the kill fixes the timing  
If step 3 prints `143`, the signal was 15 and not 9; the arithmetic 128 plus the signal number is the rule either way  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: not-reproducible -->

<!-- labcheck: needs /tmp/lab -->

This output depends on state an earlier chapter created, and the steps above assume it is there

```
kill -l | head -3
printf '#!/bin/sh\ntrap "echo caught TERM; exit 0" TERM\nsleep 5 &\nwait\n' > /tmp/lab/trap.sh
sh /tmp/lab/trap.sh & T=$!; sleep 1; kill -TERM $T; wait $T; echo "exit=$?"
sh -c 'sleep 30 & p=$!; kill -9 "$p"; wait "$p"; echo "exit=$?"'
```

Real output from the machine I ran it on

This output depends on state an earlier chapter created, and the steps above assume it is there

```
 1) SIGHUP	 2) SIGINT	 3) SIGQUIT	 4) SIGILL	 5) SIGTRAP
 6) SIGABRT	 7) SIGBUS	 8) SIGFPE	 9) SIGKILL	10) SIGUSR1
11) SIGSEGV	12) SIGUSR2	13) SIGPIPE	14) SIGALRM	15) SIGTERM
caught TERM
exit=0
Killed
exit=137
```

What it proves: a signal is a number with a name, a process can answer some of them and none can answer 9, and the exit code tells the caller which one happened  
What differs on your machine: the signal list if your kernel differs, and nothing else  

</details>
