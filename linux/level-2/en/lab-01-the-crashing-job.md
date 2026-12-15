# Level two lab: a job that falls over every night

## The ticket

A scheduled job runs at night and falls over without a clear message  
The server reports plenty of memory  
And a likely cause plus one step to confirm it is what is wanted  

## Step 1: The kernel and its command line

```
uname -r; dmesg | grep "Command line" | head -1 | cut -c1-120
```

Real output  

```
7.3.4
[    0.000000] Command line: console=hvc0 rootfstype=ext4 root=/dev/vda rw init=/__modal/runch-agent ip=172.20.6.228::172.20.0.1:255.255.0.0:modal:eth0:off clocksource=kvm-clock
```

## Step 2: The memory that is really available

```
free -m | head -2
```

Real output  

```
               total        used        free      shared  buff/cache   available
Mem:            1993          79        1221           0         692        1677
```

## Step 3: Load and pressure

```
cat /proc/loadavg; nproc
```

Real output  

```
0.00 0.00 0.00 2/76 1540
1
```

## Step 4: Storage and its options

```
df -h / | tail -1; mount | grep " / " | head -1
```

Real output  

```
/dev/root       504G   13G  492G   3% /
/dev/vda on / type ext4 (rw,noatime,discard,prjquota)
```

## The analysis

Memory holds 1677 MB available of 1993  
Load is zero on a single core machine  
And the disk is three percent used  

So the job does not fall over because the machine is squeezed  
The likelier cause is the job asking beyond its own ceiling, or failing somewhere else  

And the step that confirms it  
Run the job yourself while watching memory  
If memory drops to the point of a kill the cause is memory  
And if it does not, the cause is inside the job  

## Lab exercise

Run the four steps while the job runs  
Write a three line answer with the figure that moved, the verdict, and the next step  

<details>
<summary>Answer</summary>

The answer looks like  

Available memory was this before the run and this during it  
Load stayed at this and the disk at this  
The verdict is memory, or the job itself  

If the figure that moved was available and it neared zero the cause is memory  
If every figure stayed put the cause is in the code or the input  
And measuring during the run rather than after it is what separates them  

</details>
