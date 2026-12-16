# 3 A process eating the processor and nobody knows which

Chapter lab: [03-processes-lab.md](03-processes-lab.md)  

## The situation

A machine suddenly became slow  
The question is what is eating the processor or the memory  
And the full list is long and mostly useless  

## The command and its output

```
ps aux --sort=-%mem | head -3
```

Real output  

```
USER        PID %CPU %MEM     VSZ    RSS TTY      STAT START   TIME COMMAND
sandbox     814  0.3  0.4 1265192   8856 ?        Ssl  15:41   0:00 /usr/local/bin/agent-exec-server --mode sealed-boot --port 8080
sandbox    1112  0.0  0.1    7524   3532 ?        R    15:43   0:00 ps aux --sort=-%mem
```

## What it proves and what it does not

What it proves  
The largest memory consumer on this machine takes 0.4 percent  
The sort was by memory, not by processor  
And state `R` means running right now  

What it does not prove  
It does not prove the machine is busy  
This is one instant and the process that hurts may appear right after  
And it does not prove a figure measured on one core means the same on four  

## What breaks it

`%CPU` in `ps` is not an instant ratio  
It is an average over the process's lifetime  
So a process that burned the processor for an hour and stopped still reads high  

And the case where the command lies  
`ps aux` shows your own user's processes in full  
Other users' processes appear by name only on some systems, without details  

## Exercise

Show the top two by processor  
Compare them with the top two by memory  
And say whether the order changed  

<details>
<summary>Answer</summary>

```
ps aux --sort=-%cpu | head -3; ps aux --sort=-%mem | head -3
```

Real output  

```
USER        PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
sandbox     814  0.3  0.4 1265192 9208 ?        Ssl  15:41   0:00 /usr/local/bin/agent-exec-server --mode sealed-boot --port 8080
root         11  0.1  0.0      0     0 ?        I    15:41   0:00 [kworker/0:1-mm_percpu_wq]
USER        PID %CPU %MEM     VSZ    RSS TTY      STAT START   TIME COMMAND
sandbox     814  0.3  0.4 1265192   8856 ?        Ssl  15:41   0:00 /usr/local/bin/agent-exec-server --mode sealed-boot --port 8080
sandbox    1112  0.0  0.1    7524   3532 ?        R    15:43   0:00 ps aux --sort=-%mem
```

The order changed  
A kernel worker appeared in the processor list and not in the memory one  
And what burns processor does not necessarily hold memory  
And the reverse is true  

</details>
