# 6 A service that should start with the machine and is not running

Chapter lab: [06-systemd-lab.md](06-systemd-lab.md)  

## The situation

Someone says the service starts by itself with the machine  
You see it is not running  
And the question is who is supposed to start it at all  

## The command and its output

```
ps -p 1 -o comm=; ls /etc/systemd/system | wc -l
```

Real output  

```
runch-agent
14
```

## What it proves and what it does not

What it proves  
Process one is named `runch-agent`, not `systemd`  
And the unit directory holds 14 files  

What it does not prove  
It does not prove the service will not start  
The files exist but whatever reads them is not running  

Which means those files are configuration text  
And whatever executes them has to be process one  

## What breaks it

Two routes start a service with the machine  
`systemd` reads units  
The older system reads scripts in `/etc/init.d`  

And the case where the command lies  
If `systemd` runs as a service rather than as process one  
`ps -p 1` shows something else while the commands still work  
So presence of `systemd` is not judged from process one alone  

## Exercise

Try to read a service's state with `systemctl`  
And compare the file's existence with the service's existence  

<details>
<summary>Answer</summary>

```
systemctl status dbus 2>&1 | head -3; ls /etc/systemd/system | wc -l
```

Real output  

```
System has not been booted with systemd as init system (PID 1). Can't operate.
Failed to connect to bus: Host is down
14
```

The command refused because `systemd` is not process one  
And yet 14 unit files exist  

So the files are no proof the service runs  
And whoever opens a file and assumes the service is up is building on nothing  

</details>
