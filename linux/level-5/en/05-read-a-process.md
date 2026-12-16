# 5 Read a running process from inside

Chapter lab: [05-read-a-process-lab.md](05-read-a-process-lab.md)  

Every process has a directory named after its number under `/proc`  
And that directory is not an ordinary file  
It is an interface onto the process itself  

What sits inside changes with the process  
And when the process closes, the directory disappears  

## The exercise

### Step 1: Start a process that lives a while

```
sleep 30 & P=$!; sleep 0.3; echo "pid=$P"
```

`&` runs the command in the background  
`$!` takes its process number  

Real output  

```
pid=1388
```

That number is what we read by  

What this proves  
Every process has a number  
And the number is the address you reach it through  

### Step 2: Read its state

```
grep -E "^(Name|State|Uid|Threads|VmRSS)" /proc/1388/status
```

Real output  

```
Name:	sleep
State:	S (sleeping)
Uid:	1000	1000	1000	1000
VmRSS:	    1680 kB
Threads:	1
```

Name `sleep`, state sleeping  
User 1000  
Memory 1680 kilobytes  
One thread  

What this proves  
This file reports state at the instant you read it  
And state `S` means waiting on an event, not running on the processor  

### Step 3: See the files it holds open

```
ls -l /proc/1388/fd
```

Real output  

```
lr-x------ 1 sandbox sandbox 64 Dec 15 11:08 0 -> /dev/null
l-wx------ 1 sandbox sandbox 64 Dec 15 11:08 1 -> pipe:[3518]
l-wx------ 1 sandbox sandbox 64 Dec 15 11:08 2 -> pipe:[3518]
lr-x------ 1 sandbox sandbox 64 Dec 15 11:08 3 -> pipe:[3509]
```

Four numbers  
Zero points at `/dev/null`  
One and two point at the same pipe  
Three points at another pipe  

What this proves  
Numbers 0, 1 and 2 are input, output and error  
And anything after them is what the process opened itself  

### Step 4: See where it runs from

```
readlink /proc/1388/cwd; readlink /proc/1388/exe
```

Real output  

```
/tmp
/usr/bin/sleep
```

Current directory `/tmp`  
Executable file `/usr/bin/sleep`  

What this proves  
The process carries its location and its binary  
And an investigator can tell where it was started from  

### Step 5: Read its limits

```
grep -E "Max open files|Max processes" /proc/1388/limits
```

Real output  

```
Max processes             15672                15672                processes 
Max open files            1024                 4096                 files     
```

Soft limit for files 1024, hard 4096  
The same numbers you saw in the shell  

What this proves  
Limits are inherited from the shell into the process  
And this file shows both side by side  

### Step 6: Read the command line

```
tr "\0" " " < /proc/1388/cmdline
```

Real output  

```
sleep 30
```

The exact command it was started with  

What this proves  
The process is not hidden  
Everything in its directory is plain text files  

### Step 7: Watch the directory vanish

When the process finishes, `/proc/1388` disappears  

What this proves  
`/proc` is not a disk  
It is a view of the kernel's state at this moment  
And what is not there cannot be found there  

## What changes on your machine

Process numbers differ  
Reading another user's process needs rights  
And some systems close `/proc` reading to other users entirely  
