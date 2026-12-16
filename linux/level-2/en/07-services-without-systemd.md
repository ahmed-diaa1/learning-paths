# 7 Services that start themselves without systemd

Chapter lab: [07-services-without-systemd-lab.md](07-services-without-systemd-lab.md)  

On any machine some services run without anyone starting them  
And the question is who started them  

If `systemd` is absent the route changes  
But the thing that starts itself is still there  

## The exercise

### Step 1: Look at process number one

```
ps -p 1 -o pid,comm,args --no-headers
```

Real output  

```
     1 runch-agent     /__modal/runch-agent runch.memory_bursting
```

Process one here is named `runch-agent`  
Not `systemd` and not `init`  

What this proves  
Whoever starts the machine is the first process  
And its identity decides which service system is running  

### Step 2: Look at the old scripts

```
ls /etc/init.d | wc -l
```

Real output  

```
16
```

Sixteen scripts present  

What this proves  
Those files stay even when whatever ran them changed  
And a file being present is no proof it runs  

### Step 3: Look inside one of them

```
head -3 /etc/init.d/apparmor
```

Real output  

```
#!/bin/sh
# ----------------------------------------------------------------------
#    Copyright (c) 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007
```

An ordinary shell script starting with a line naming its interpreter  

What this proves  
The old service system was simple  
Text scripts run in order  

### Step 4: Look at scheduled jobs

```
ls /etc/cron.daily
```

Real output  

```
apport
apt-compat
dpkg
google-chrome
man-db
sysstat
```

Six scripts that run every day  

What this proves  
Here is a second route for services  
Not a service running all the time, but work done at a set time  

### Step 5: Read a schedule file

```
cat /etc/cron.d/e2scrub_all
```

Real output  

```
30 3 * * 0 root test -e /run/systemd/system || SERVICE_MODE=1 /usr/lib/x86_64-linux-gnu/e2fsprogs/e2scrub_all_cron
10 3 * * * root test -e /run/systemd/system || SERVICE_MODE=1 /sbin/e2scrub_all -A -r
```

The first five columns are the time and date  
Then the user the command runs as  
Then the command itself  

And the `test -e /run/systemd/system` part checks whether `systemd` is present  
If it is, the command does not run  

What this proves  
The same job can be written twice  
Once for `systemd` and once for what is not `systemd`  
And the condition is what prevents running twice  

### Step 6: Look at the scheduling tool itself

```
command -v crontab
```

Real output  

```
```

No output  
The tool is not present  

What this proves  
The files exist and the scheduling does not run  
And that is the difference between a written configuration and a running service  

### Step 7: Tie this to a review

Whatever starts itself must be found in two places  
The scheduling directories  
And the list of services started with the machine  

What this proves  
A review is not one tool  
It is reading the places the system reads from  

## What changes on your machine

With `systemd` you will find process one named `systemd`  
`crontab` will exist  
And jobs will live in `systemctl list-timers` rather than `/etc/cron.daily`  
