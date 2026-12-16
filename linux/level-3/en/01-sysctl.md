# 1 The kernel, tuned from files

Chapter lab: [01-sysctl-lab.md](01-sysctl-lab.md)  

The kernel holds hundreds of settings, each with a file in `/proc/sys`, and those files read and write like any other file. The tool that gathers them is `sysctl`, which reads the same files under clearer names.  

## Why this matters

Every one of those settings changes system behaviour. Some are security settings, like protection against a flood of half-open connections. Some are network settings, like forwarding. Some buy performance.  

And the difference that catches people: the value you change now reverts at reboot, while the one written to a file persists.  

## The lab

### Step 1: read two settings that matter

```
sysctl net.ipv4.ip_forward net.ipv4.tcp_syncookies
```

Real output:  

```
net.ipv4.ip_forward = 0
net.ipv4.tcp_syncookies = 1
```

`ip_forward` at zero means the machine does not pass packets between two networks, which is correct on an ordinary box, and setting it to one turns the machine into a router, which is a decision and not a detail.  

`tcp_syncookies` at one means protection against a flood of half-open connections is on.  

What this proves: two settings on one line carry two different security facts, and anyone working in security has to read them.  

What will differ on your machine: the values, and a server may show `ip_forward = 1` if it routes or hosts containers.  

### Step 2: read the same value from the original file

```
cat /proc/sys/net/ipv4/ip_forward
ls -l /proc/sys/net/ipv4/ip_forward
```

Real output:  

```
0
```

```
-rw-r--r-- 1 root root 0 Dec 15 08:29 /proc/sys/net/ipv4/ip_forward
```

What this proves: `sysctl` is not magic, it reads the same file you read, and the file shows size zero because the value is not stored as bytes on disk.  

The permissions say root writes and everyone reads.  

### Step 3: understand how a change sticks

A change now is made with `sudo sysctl -w net.ipv4.ip_forward=0`, and a permanent change is written into a file under `/etc/sysctl.d/`.  

That difference matters: change only the running value and everything returns after a reboot, which is how someone sets a server up, comes back a month later, and finds a setting gone.  

What this proves: a setting has two homes, one for the moment and one for good, and leaving one of them out produces behaviour that looks strange.  

I did not run that command because it needs root. On your machine you run it and watch the value change with `cat` afterwards.  

### Step 4: know that some settings are closed for security

Servers tune a lot of these: not answering ICMP from outside, turning off packet forwarding, enabling network attack protections.  

What matters is not memorising them, it is knowing they exist and being able to read and explain them.  

What this proves: one file can change the security of a whole machine, and whoever does not know it leaves it as it is for years.  

## Wrong ideas

Kernel settings are for specialists. They are text files read with one command, and anyone working in security ends up in them daily.  

Changing the running value is enough. It reverts at reboot, and without a file in `/etc/sysctl.d/` you changed nothing.  

## What will differ on your machine

The values and the file names. What stays is reading a value and understanding it before touching it.  

## Something that makes a difference

Before tuning a server, save `sysctl -a` to a file. After any change, compare. The difference is what actually changed.  
