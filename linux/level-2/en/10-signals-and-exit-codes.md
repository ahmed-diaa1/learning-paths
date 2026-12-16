# 10 Signals and exit codes

Chapter lab: [10-signals-and-exit-codes-lab.md](10-signals-and-exit-codes-lab.md)  

When you kill a process a message is sent, not a command executed  
That message is called a signal  

And the number that comes back tells you how the process died  

## The exercise

### Step 1: Look at the signal list

```
kill -l | head -3
```

Real output  

```
 1) SIGHUP	 2) SIGINT	 3) SIGQUIT	 4) SIGILL	 5) SIGTRAP
 6) SIGABRT	 7) SIGBUS	 8) SIGFPE	 9) SIGKILL	10) SIGUSR1
11) SIGSEGV	12) SIGUSR2	13) SIGPIPE	14) SIGALRM	15) SIGTERM
```

Every signal has a number and a name  
The number is what gets sent, the name is for reading  

What this proves  
Killing is not one state  
Different signals carry different meanings  

### Step 2: Send the termination signal

```
sleep 30 & P=$!; kill -TERM $P; wait $P; echo "term-exit=$?"
```

Real output  

```
term-exit=143
```

143 is 128 plus 15  
And 15 is the number of `SIGTERM`  

What this proves  
The exit code names the signal that killed the process  
And 128 is the base the signal number is added to  

### Step 3: Send the signal that cannot be refused

```
sleep 30 & P=$!; kill -KILL $P; wait $P; echo "kill-exit=$?"
```

Real output  

```
p6.sh: line 4:  2015 Killed                  sleep 30
kill-exit=137
```

137 is 128 plus 9  
And 9 is `SIGKILL`  
The shell printed the word `Killed`  

What this proves  
`SIGKILL` never reaches the process  
The kernel carries it out  
Which is why it can be neither refused nor handled  

### Step 4: Catch the signal yourself

```
bash -c 'trap "echo caught-term; exit 0" TERM; sleep 5 & wait' & sleep 0.3; kill -TERM $!; wait $! 2>/dev/null; echo "trapped-exit=$?"
```

`trap` sets a command to run when the signal arrives  

Real output  

```
caught-term
trapped-exit=0
```

The process received the signal, ran the command, and exited with zero  

What this proves  
A signal is a message and the process may answer it  
And `SIGTERM` means I am asking you to close, not killing you  

### Step 5: Tie this to services

A server shutting down receives `SIGTERM` so it can close connections and flush what it holds  
If it does not answer within a set time it receives `SIGKILL`  

What this proves  
The difference between the two signals is the difference between an orderly close and an instant one  
And whoever runs a service must know which one they are sending  

### Step 6: Read the code in logs

A service that exited with 137 was killed with `SIGKILL`  
143 means someone sent `SIGTERM`  
Zero means it exited on its own, successfully  

What this proves  
The exit code is a diagnostic tool  
And whoever reads a log knows the cause of a stop from one number  

### Step 7: State what could not be done

I could not watch a signal arrive without an analysis tool  
Because `strace` is not installed on this machine  

What this proves  
What I saw is the result  
And the instant itself needs another tool  

## What changes on your machine

Your signal list carries extra numbers depending on the system  
The codes you see stay the same because they are computed from the signal number  
And in a script, 143 has to be treated as an ordinary shutdown rather than an error  
