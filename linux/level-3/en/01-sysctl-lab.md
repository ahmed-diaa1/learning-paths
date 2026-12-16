# Chapter 1 lab: a setting, the file behind it, and what survives

Chapter: [01-sysctl.md](01-sysctl.md)  

The lab for chapter one alone  
Expected time is ten minutes  

## What you will do

Read one kernel setting two ways and see they are the same thing  
Then try to change it and read what the kernel answers  
And notice that the command's exit code does not agree with its own message  

## What you need

Linux with `sysctl`, `cat`  
Nothing that needs root, and one step is about not having it  

## Steps

1 Read a setting through the tool and through the file

```
sysctl kernel.pid_max
cat /proc/sys/kernel/pid_max
```

2 Read a second one that decides how eagerly the machine swaps

```
sysctl vm.swappiness
```

3 Try to change the first one

```
sysctl -w kernel.pid_max=4194304
echo "exit=$?"
```

## What success looks like

Step 1 prints the same number twice, once as `name = value` and once bare  
Step 2 prints one `name = value` line  
Step 3 prints a permission message, and here is the part worth reading: on the machine I ran this on the message says the change was ignored and the exit code is still `0`  

That exit code is the lesson: a tool that reports success while its own message says the write did not happen  
If you are root, step 3 succeeds and the value changes until the next boot, which is the difference between the moment and permanence that the chapter is about  

## Mark yourself

<details>
<summary>Answer</summary>

```
sysctl kernel.pid_max; cat /proc/sys/kernel/pid_max; sysctl vm.swappiness
sysctl -w kernel.pid_max=4194304; echo "exit=$?"
```

Real output from the machine I ran it on

```
kernel.pid_max = 262144
262144
vm.swappiness = 60
sysctl: permission denied on key "kernel.pid_max", ignoring
exit=0
```

What it proves: every `sysctl` name is a file under `/proc/sys`, the tool is a reader and writer of those files, and its exit code is not proof that the write landed  
What differs on your machine: the values, and whether you had the rights to write  

</details>
