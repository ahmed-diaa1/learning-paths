# 6 Where the time comes from

Chapter lab: [06-where-time-comes-from-lab.md](06-where-time-comes-from-lab.md)  

The time shown in any log is the most important thing in an investigation  
And if the clock is wrong the whole log is wrong  

The clock is not one thing  
There is the machine's clock and there is the timezone it is printed in  

## The exercise

### Step 1: Read the local time

```
date
```

Real output  

```
Tue Dec 15 11:09:55 EET 2026
```

Local time with the zone name after it  

What this proves  
`EET` is part of the output  
And whoever reads a log must know the zone it was written in  

### Step 2: Read the same instant in universal time

```
date -u
```

Real output  

```
Tue Dec 15 09:09:55 UTC 2026
```

The same instant exactly, two hours apart  

What this proves  
The instant is one, what changes is how it is printed  
And a log written in UTC reads correctly anywhere  

### Step 3: See where the zone came from

```
cat /etc/timezone; echo "TZ=$TZ"
```

Real output  

```
Etc/UTC
TZ=Africa/Cairo
```

The file says UTC  
The variable says Cairo  

What this proves  
The variable wins over the file  
And what decides the printing is the environment the process runs in  

### Step 4: Read the uptime

```
cat /proc/uptime
```

Real output  

```
528.19 566.00
```

The first number is seconds since the machine booted  
The second is total idle seconds across all cores  

What this proves  
Elapsed time is measured from the boot instant  
And this machine has been up about nine minutes  

### Step 5: Read the boot instant itself

```
grep btime /proc/stat
```

Real output  

```
btime 1797325267
```

That is the time as a number counted from 1970  

What this proves  
The boot instant is stored as a number  
And everything else is computed from it  

### Step 6: Try the tool that sets the clock

```
timedatectl
```

Real output  

```
System has not been booted with systemd as init system (PID 1). Can't operate.
Failed to connect to bus: Host is down
```

The tool exists but cannot operate  

What this proves  
A tool is not proof the service behind it exists  
And a machine without `systemd` needs another route  

### Step 7: Tie this to logs

If the clock is two hours behind, every log line is two hours behind  
And when you compare two machines you must know which zone each prints in  

What this proves  
Setting the clock is not a nicety  
It is a precondition for comparing any two logs  

## What changes on your machine

Your zone is usually set in `/etc/localtime`  
Some machines sync time from the network and some trust the hardware clock  
And on a virtual machine the clock comes from the host  
