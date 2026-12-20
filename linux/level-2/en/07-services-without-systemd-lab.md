# Chapter 7 lab: a service that comes up without systemd

Chapter: [07-services-without-systemd.md](07-services-without-systemd.md)  

The lab for chapter seven alone  
Expected time is fifteen minutes  

## What you will do

Write the smallest service there is: a loop that writes a line every second  
Start it detached, keep its number in a file, check it is the process you think it is, then stop it  
And see the one weakness every pid file has  

## What you need

Linux with `sh`, `setsid`, `ps`, `kill`, `tr`, `cat`  
Nothing that needs root  

## Steps

1 Write the service

```
mkdir -p /tmp/lab
printf '#!/bin/sh\nwhile :; do date "+%%H:%%M:%%S" >> /tmp/lab/svc.log; sleep 1; done\n' > /tmp/lab/svc.sh
```

2 Start it detached and keep the number

```
setsid sh /tmp/lab/svc.sh &
echo $! > /tmp/lab/svc.pid
sleep 2
ps -o pid,ppid,cmd -p "$(cat /tmp/lab/svc.pid)"
```

3 Prove it is writing

```
head -3 /tmp/lab/svc.log
```

4 Before you kill it, check that the number still belongs to your service

```
tr '\0' ' ' < /proc/$(cat /tmp/lab/svc.pid)/cmdline; echo
```

5 Stop it and look at what is left

```
kill "$(cat /tmp/lab/svc.pid)"
sleep 1
ps -p "$(cat /tmp/lab/svc.pid)"
echo "exit=$?"
ls /proc/$(cat /tmp/lab/svc.pid)
```

## What success looks like

Step 2 prints one line with a process number, a parent number and `sh /tmp/lab/svc.sh`  
Step 3 prints three timestamps one second apart  
Step 4 prints the command line of the process, which is how you check a pid file before trusting it  
Step 5 prints `exit=1` and a message that the directory does not exist, because the process is gone  

The lesson is in step 5: the pid file is now stale and still holds a number the system will give to some other program later  
That is why you check step 4 before you kill, on every machine that has no service manager to do it for you  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: volatile -->

```
setsid sh /tmp/lab/svc.sh &
echo $! > /tmp/lab/svc.pid
sleep 2
ps -o pid,ppid,cmd -p "$(cat /tmp/lab/svc.pid)"
head -3 /tmp/lab/svc.log
tr '\0' ' ' < /proc/$(cat /tmp/lab/svc.pid)/cmdline; echo
kill "$(cat /tmp/lab/svc.pid)"; sleep 1
ps -p "$(cat /tmp/lab/svc.pid)"; echo "exit=$?"
ls /proc/$(cat /tmp/lab/svc.pid)
```

Real output from the machine I ran it on

This output depends on the machine it was recorded on: the numbers, the sizes and the timing change from one host to the next

```
    PID    PPID CMD
     21       2 sh /tmp/lab/svc.sh
22:06:06
22:06:07
22:06:09
sh /tmp/lab/svc.sh 
    PID TTY          TIME CMD
exit=1
ls: cannot access '/proc/21': No such file or directory
```

What it proves: a service is a process that does not need a terminal, a pid file is a note to yourself and not proof, and `proc` is how you check the note  
What differs on your machine: the numbers and the timestamps  

</details>
