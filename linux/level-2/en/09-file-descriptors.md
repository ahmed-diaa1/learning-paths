# 9 The numbers every process talks through

Chapter lab: [09-file-descriptors-lab.md](09-file-descriptors-lab.md)  

A process does not deal with files by name  
It deals with small numbers starting at zero  

And those numbers are what make redirection and pipes possible  

## The exercise

### Step 1: Look at the current process's numbers

```
ls -l /proc/self/fd
```

Real output  

```
lr-x------ 1 sandbox sandbox 64 Dec 15 11:16 0 -> /dev/null
l-wx------ 1 sandbox sandbox 64 Dec 15 11:16 1 -> pipe:[4631]
l-wx------ 1 sandbox sandbox 64 Dec 15 11:16 2 -> pipe:[4628]
lr-x------ 1 sandbox sandbox 64 Dec 15 11:16 3 -> pipe:[4618]
lr-x------ 1 sandbox sandbox 64 Dec 15 11:16 4 -> /proc/1794/fd
```

Zero is input  
One is output  
Two is error  
And number four is the command itself, reading the directory  

What this proves  
Everything the process talks through has a number  
And the first three are reserved with fixed meaning  

### Step 2: Count the numbers

```
ls /proc/self/fd | wc -l
```

Real output  

```
5
```

Five numbers  

What this proves  
A simple process opens few numbers  
And the extra ones are what show up in a process serving connections  

### Step 3: Open a number yourself and write into it

```
bash -c 'exec 3>/tmp/fdtest.txt; echo "line from fd3" >&3; exec 3>&-; ls -l /proc/$$/fd | head -6'
```

`exec 3>` opens the file on number three  
`>&3` points the write at that number  
And `3>&-` closes it  

Real output  

```
lr-x------ 1 sandbox sandbox 64 Dec 15 11:16 0 -> /dev/null
l-wx------ 1 sandbox sandbox 64 Dec 15 11:16 1 -> pipe:[4628]
l-wx------ 1 sandbox sandbox 64 Dec 15 11:16 2 -> pipe:[4628]
```

Number three is absent from the list  
Because it was closed before the read  

What this proves  
Numbers open and close  
And the list shows only the current instant  

### Step 4: Confirm the write happened

```
cat /tmp/fdtest.txt
```

Real output  

```
line from fd3
```

The line landed in the file  

What this proves  
The write went to a number, not a name  
And the file bound to that number received it  

### Step 5: Understand the pipe

Numbers one and two in the output point at `pipe`  
Meaning the process output goes to a pipe, not a file  

What this proves  
A pipe in Linux is nothing special  
It is two numbers in two processes pointing at the same end  

### Step 6: See an attempt that failed

I tried to count the numbers of the `cat` process while it ran  
The measurement returned zero because the process finished before I could read  

What this proves  
Measuring a short-lived process needs timing  
And what did not work is stated, not hidden  

### Step 7: Tie this to the file limit

The limit you saw in the previous level is the limit on these numbers  
When you reach it every new open fails  

What this proves  
The limit is not per type  
It is on the whole table, files and connections together  

## What changes on your machine

The count depends on the process  
On a server running a large service you will see hundreds of numbers  
And to see connections use `ss -p` and read the numbers at the end of the line  
