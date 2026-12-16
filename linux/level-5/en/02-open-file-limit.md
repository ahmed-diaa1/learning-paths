# 2 The open file limit when it closes in on you

Chapter lab: [02-open-file-limit-lab.md](02-open-file-limit-lab.md)  

Every open file and every network connection takes a number in the process's table  
That table has a maximum  

When you reach it everything new fails  
And the message you get does not tell you that you hit a limit  
It tells you which operation failed  

This chapter reaches the limit itself and measures it  

## The exercise

### Step 1: Read the limit

```
ulimit -n
```

Real output  

```
1024
```

That number is the most open files one process may hold  
It is a soft limit you may raise up to the hard one  

What this proves  
This ceiling is a single number governing everything  
Files, connections and pipes all share one table  

### Step 2: Reach the limit by opening files

```
python3 -c "
import os
fds=[]
try:
    while True:
        fds.append(os.open('/dev/null', os.O_RDONLY))
except OSError as e:
    print('stopped at', len(fds), 'files:', e)
"
```

The loop opens a file and keeps its number in a list  
If the open fails the exception stops the loop and prints the count  

Real output  

```
stopped at 1020 files: [Errno 24] Too many open files: '/dev/null'
```

1020, not 1024  
Because four numbers were already taken by the process itself  

What this proves  
The limit counts against the whole process  
What you count is part of the table, not all of it  

### Step 3: Watch the failure hit something else

When the loop reached the limit the interpreter itself tried to read a directory to print the exception  
So a second exception of the same kind appeared  

Real output, trimmed  

```
OSError: [Errno 24] Too many open files: '/tmp'
Original exception was:
Traceback (most recent call last):
OSError: [Errno 24] Too many open files: '/dev/null'
```

What this proves  
The limit does not stop only the code you wrote  
It stops anything inside the process that needs a new number  
Even handling the error fails  

### Step 4: Repeat the experiment with network connections

```
python3 -c "
import socket
s=[]
try:
    while True:
        x=socket.socket(); x.bind(('127.0.0.1',0)); x.listen(1); s.append(x)
except OSError as e:
    print('stopped at', len(s), 'listeners:', e)
"
```

Real output  

```
stopped at 1020 listeners: [Errno 24] Too many open files
```

The exact same number  
Even though these are network connections and the earlier ones were a file on disk  

What this proves  
The table is one table  
There is no separate ceiling for files and one for connections  

### Step 5: Tie the number to real connection counts

If a server serves a thousand connections at once  
it is exactly at the limit  
and every new connection is refused with an error that does not tell the caller the server is full  

What this proves  
Raising the limit is a first step for any server under load  
And the default limit is not fit for a server at all  

### Step 6: Read the hard limit

```
ulimit -Hn; ulimit -Sn
```

Real output  

```
4096
1024
```

The hard limit is 4096  
The soft one is 1024  

What this proves  
The soft limit is what closes in on you  
The hard limit is the ceiling you may not cross  
And what set the hard limit here is the container's configuration, not the physical machine  

### Step 7: Raise the soft limit yourself

```
ulimit -n 4096 && ulimit -n
```

Real output  

```
4096
```

The command worked because the new value equals the hard limit exactly  

What this proves  
Raising is allowed to a user without administrative rights  
Provided you stay under the hard limit  

### Step 8: Try to cross the hard limit

```
ulimit -n 2000000
```

Real output  

```
bash: line 1: ulimit: open files: cannot modify limit: Operation not permitted
```

And after the failure the value is unchanged  

What this proves  
The hard limit is a real ceiling imposed from outside the process  
And the message says `Operation not permitted`, not that the number was wrong  

## What changes on your machine

Your soft limit may be 1024 or higher depending on distribution  
The number you reach will be 1024 minus the reserved descriptors  
And on macOS the numbers are entirely different  

To make it permanent you need a change in system settings  
Because `ulimit` in a shell applies to that shell and the commands inside it only  
And if the hard limit itself is fixed by the container you are inside, you cannot cross it from within  
