# Chapter 3 lab: start a process, stop it politely, read what it left

Chapter: [03-processes.md](03-processes.md)  

The lab for chapter three alone  
It does not need the chapters after it  
Expected time is fifteen minutes  

## What you will do

Start a process in the background and find its number  
Read its state from two places  
Stop it with the polite signal and with the rude one  
And read the exit code each way leaves behind  

## What you need

Linux with `ps`, `kill`, `sleep`, `grep`  
Nothing that needs root  

## Steps

1 Start a sleeper and read it

```
sleep 300 &
SP=$!
ps -o pid,stat,cmd -p "$SP"
```

2 Read its state from the kernel's own file

```
grep -E '^(Name|State)' /proc/$SP/status
```

3 Stop it politely

```
kill -TERM "$SP"
sleep 1
ps -p "$SP"
echo "exit=$?"
```

4 Read the exit code of a process that ends on its own

```
sh -c 'exit 7'
echo "exit=$?"
```

5 Kill one with the rude signal, from a script so the shell does not hide the number

```
printf '#!/bin/sh\nsleep 300 &\np=$!\nkill -9 "$p"\nwait "$p"\necho "exit=$?"\n' > /tmp/lab/sig.sh
sh /tmp/lab/sig.sh
```

## What success looks like

Step 1 prints one line under the header with state `S` and the command `sleep 300`  
Step 2 prints `Name:` as `sleep` and `State:` as `S (sleeping)`  
Step 3 prints only the header and then `exit=1`, because the process is gone and `ps` could not find it  
Step 4 prints `exit=7`  
Step 5 prints `exit=137`  

If step 3 prints the process again  
then the signal was not delivered, and the usual cause is that `SP` is empty because step 1 ran in a different shell  

If step 5 prints a number other than 137  
then the shell in the script is not the one I used; 137 is 128 plus 9, so any other number means a different signal arrived  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: needs-review -->

```
sleep 300 &
SP=$!
ps -o pid,stat,cmd -p "$SP"
grep -E '^(Name|State)' /proc/$SP/status
kill -TERM "$SP"; sleep 1; ps -p "$SP"; echo "exit=$?"
sh -c 'exit 7'; echo "exit=$?"
```

Real output from the machine I ran it on

```
   PID STAT CMD
  1755 S    sleep 300
Name:	sleep
State:	S (sleeping)
   PID TTY          TIME CMD
exit=1
exit=7
```

And the rude signal from the script

```
exit=137
```

What it proves: a process has a number, a state and a parent, the polite signal lets it end and the rude one does not, and the shell tells you which one happened through the exit code  
What differs on your machine: the process number, and the columns your `ps` shows  

</details>
