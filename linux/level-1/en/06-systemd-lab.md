# Chapter 6 lab: a service that should be up and is not

Chapter: [06-systemd.md](06-systemd.md)  

The lab for chapter six alone  
It does not need the chapters after it  
Expected time is fifteen minutes  

## What you will do

Ask the service manager about one service three ways  
Read the unit file that describes it, which is a plain text file  
And learn to separate started from enabled, because that pair is what most service problems turn on  

## What you need

A machine where systemd is the init system, which is most Linux installs  
If systemd is not running, as on the machine I write from, you still do the unit file steps and the rest is written out for you  

## Steps

1 Ask about a service

```
systemctl status ssh | head -5
```

2 Ask whether it starts with the machine

```
systemctl is-enabled ssh
```

3 Ask the journal for its last lines

```
journalctl -u ssh -n 5
```

4 Read the unit file itself, which is a plain text file even when the manager is not running

```
sed -n '1,8p' /lib/systemd/system/apparmor.service
```

5 On your machine, when the service is up, compare the two words that look alike

```
systemctl is-active ssh
systemctl is-enabled ssh
```

## What success looks like

On a machine with systemd, step 1 prints three lines worth reading: `Loaded:` with the unit file path and whether it is enabled, `Active:` with the state and how long it has been in it, and `Main PID:` with the process number  
Step 2 prints `enabled` or `disabled`  
Step 4 prints the `[Unit]` section with `Description=` and the ordering lines  
Step 5 prints `active` and then `enabled`, and the two can disagree: a service can be running now and still not come back after a reboot  

On the machine I ran this on, systemd is not the init system, so steps 1 to 3 and 5 print their failure rather than a status  
Here is that failure as it came

```
System has not been booted with systemd as init system (PID 1). Can't operate.
Failed to connect to bus: Host is down
Failed to get unit file state for ssh.service: No such file or directory
No journal files were found.
-- No entries --
```

That failure is itself the lesson of the chapter: the command is a client talking to a manager over a socket, and when the manager is absent the client says so instead of guessing  
If you see that on a machine you expected to have systemd, the question is what PID 1 is, and `ps -p 1 -o comm=` answers it  

## Mark yourself

<details>
<summary>Answer</summary>

```
systemctl status ssh 2>&1 | head -3
systemctl is-enabled ssh 2>&1 | head -2
journalctl -u ssh -n 2 2>&1 | head -2
sed -n '1,8p' /lib/systemd/system/apparmor.service
```

Real output from the machine I ran it on

```
System has not been booted with systemd as init system (PID 1). Can't operate.
Failed to connect to bus: Host is down
Failed to get unit file state for ssh.service: No such file or directory
No journal files were found.
-- No entries --
[Unit]
Description=Load AppArmor profiles
DefaultDependencies=no
Before=sysinit.target
After=local-fs.target
After=systemd-journald-audit.socket
RequiresMountsFor=/var/cache/apparmor
AssertPathIsReadWrite=/sys/kernel/security/apparmor/.load
```

What it proves: the unit file is data you can read without any daemon, and the client's failure tells you which layer is missing  
What differs on your machine: if systemd runs there, you get a status instead of the failure, and that status is what the chapter teaches you to read  

</details>
