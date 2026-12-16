# 4 A check run once and then forgotten by everyone

Chapter lab: [04-cadence-lab.md](04-cadence-lab.md)  

## The situation

A team ran a review once and it came back clean  
Two months later something happened  
And the question is how a check becomes a habit rather than an event  

## The command and its output

```
command -v cron crontab systemctl; ls /etc/cron.daily | wc -l
```

Real output  

```
/usr/bin/systemctl
6
```

## What it proves and what it does not

What it proves  
`cron` and `crontab` are absent  
`systemctl` is present  
And six scripts sit in the daily directory  

What it does not prove  
It does not prove the check runs  
The files exist, but whatever executes them has to be running  

And the difference between scheduling and monitoring  
Scheduling runs a command at a time  
Monitoring compares the result with what is expected and alerts when it differs  

## What breaks it

A script sitting in the daily directory is no proof it ran  
If whatever executes that directory is not running  
the script stays where it is while you believe the check happens  

And the case where the command lies  
If the check runs but its result is written where nobody reads  
the check happens and whoever needs it never sees it  

## Exercise

Find which scheduling tools exist on your machine  
Count the scripts in the daily directory  
And say what you need to confirm to know the check actually runs  

<details>
<summary>Answer</summary>

```
command -v cron crontab systemctl
ls /etc/cron.daily | wc -l
systemctl list-timers 2>&1 | head -2
```

Real output  

```
/usr/bin/systemctl
6
System has not been booted with systemd as init system (PID 1). Can't operate.
```

Only `systemctl` is present  
There are six scripts  
And the command that would show the schedule cannot operate  

What you need to confirm is that whatever executes those scripts is running  
And that their result is written somewhere a person reads  

</details>
