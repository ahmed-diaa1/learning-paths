# 6 A tool that returns a failure code and nothing else

Chapter lab: [06-ping-silent-failure-lab.md](06-ping-silent-failure-lab.md)  

The hardest failure is the one with no message  
The tool returns an error number and tells you nothing  

And the cause in this case is written in one file under `/proc`  

This chapter reaches the cause without guessing  

## The exercise

### Step 1: Run the tool

```
ping -c 1 127.0.0.1; echo "exit=$?"
```

`-c 1` sends one packet  
The `echo` prints the exit code  

Real output  

```
exit=2
```

No message  
No packet  
No reply  
Just the number 2  

What this proves  
The tool failed before sending anything at all  
The failure is in the configuration, not the network  

### Step 2: Confirm the tool itself works

```
ping -V
```

Real output  

```
ping from iputils 20211215
```

The tool exists and runs  
So the failure is not the binary  

What this proves  
A missing tool and a present but forbidden tool differ  
And from outside both look like failure  

### Step 3: Look at its permissions

```
ls -l /usr/bin/ping
```

Real output  

```
-rwxr-xr-x 1 root root 76680 Jul 24  2025 /usr/bin/ping
```

The file belongs to root but carries no high-privilege bit  
So it cannot open a raw socket on its own  

What this proves  
Modern `ping` relies on a kernel permission instead of the old bit  

### Step 4: Read the permission it depends on

```
cat /proc/sys/net/ipv4/ping_group_range
```

Real output  

```
1	0
```

Those two numbers are the start and end of the group range allowed to open it  
Start 1 and end 0  
Meaning the range is empty  

What this proves  
This is the exact cause of the failure  
No group is permitted to open that socket  

### Step 5: Compare with your own group

```
id -g
```

Real output  

```
1000
```

Group 1000 is not inside an empty range  

What this proves  
Comparing the two numbers is the whole investigation  
One file and one number and you have the cause  

### Step 6: See the fix

The fix is to widen the range to include the group  
And that needs administrative rights because it is a kernel setting  

What this proves  
The problem is not the command you typed  
It is the configuration of the machine you are inside  

### Step 7: An alternative that works without rights

```
dig github.com A +stats | grep 'Query time'
```

Real output  

```
;; Query time: 8 msec
```

That number is a round trip for a DNS query  
Not the same as ICMP, but a real measurement of reachability  

What this proves  
When one tool is closed off another measures the same distance a different way  

## What changes on your machine

Your `ping_group_range` most likely holds a wide range and `ping` works  
On macOS the tool takes a different route  
And if ICMP is blocked across the network you will see failure even with a sound setting  

To find the cause of any silent failure, start from `/proc`  
