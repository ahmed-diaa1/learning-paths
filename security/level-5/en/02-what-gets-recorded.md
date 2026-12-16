# 2 What gets recorded and what does not

Chapter lab: [02-what-gets-recorded-lab.md](02-what-gets-recorded-lab.md)  

The first question in any investigation is who got in and when  
And the answer comes from files written on the machine  

What misleads people is a file that exists and is empty  
An empty file is not proof nobody entered  
It is proof nobody wrote to it  

This chapter reads those record files and separates present, empty and absent  

## The exercise

### Step 1: Ask who is logged in now

```
who
```

Real output  

```
```

No output at all  

What this proves  
`who` reads from a file holding the current state  
If that file is absent or empty you get nothing back and no reason  

### Step 2: Ask the same question with a tool that says more

```
w
```

Real output  

```
 11:06:10 up 5 min,  0 users,  load average: 0.00, 0.00, 0.00
USER     TTY      FROM             LOGIN@   IDLE   JCPU   PCPU WHAT
```

The first line says the machine has been up five minutes with zero users  
The second line is the table header with no rows under it  

What this proves  
`w` states the count plainly as zero  
And this machine has no interactive session at all  

### Step 3: Ask about past logins

```
last -n 3
```

Real output  

```
wtmp begins Mon Dec 14 14:42:18 2026
```

Not one login line  
Just a single line saying when the file began  

What this proves  
The `wtmp` file exists and is readable but holds no records  
The line stating the start is what shows the file itself works  

### Step 4: Look at the files' sizes and permissions

```
ls -l /var/log/wtmp /var/log/btmp /var/log/lastlog /var/log/faillog
```

Real output  

```
-rw-rw---- 1 root utmp      0 Feb 17  2026 /var/log/btmp
-rw-r--r-- 1 root root  32032 Dec 14 14:39 /var/log/faillog
-rw-rw---- 1 root utmp 292292 Dec 14 14:39 /var/log/lastlog
-rw-rw---- 1 root utmp      0 Feb 17  2026 /var/log/wtmp
```

`wtmp` is zero bytes  
`btmp` is zero bytes, and that one holds failed login attempts  
`lastlog` is 292 kilobytes and records each user's last login  
`faillog` is 32 kilobytes and world readable  

What this proves  
Size tells you whether a file was ever written to  
And `faillog` on this machine is open for reading to any user  

### Step 5: Read the last login per user

```
lastlog | head -5
```

Real output  

```
Username         Port     From             Latest
root                                       **Never logged in**
daemon                                     **Never logged in**
bin                                        **Never logged in**
sys                                        **Never logged in**
```

The file reports the last login for every user  
Here all of them read `Never logged in`  

What this proves  
The file is written from the moment a user is created  
And it tells a user who never logged in apart from a user who does not exist  

### Step 6: Look at the system log

```
journalctl --no-pager -n 3
```

Real output  

```
No journal files were found.
-- No entries --
```

The tool is installed but there are no journal files  
Meaning `journald` runs in memory only and does not write to disk  

What this proves  
A tool that reads is not proof there is something to read  
And a missing log can be a configuration, not an incident  

### Step 7: Confirm the absence yourself

```
ls -l /var/run/utmp /run/utmp; ls -l /var/log/auth.log
```

Real output  

```
ls: cannot access '/var/run/utmp': No such file or directory
ls: cannot access '/run/utmp': No such file or directory
ls: cannot access '/var/log/auth.log': No such file or directory
```

Both files are absent entirely  

What this proves  
`who` returned nothing because it looks for a file that is not there  
An empty file and an absent file are very different things  
And an investigator has to tell them apart before saying no trace exists  

## What changes on your machine

On a machine with a full `systemd` you will find records in `journalctl`  
On a real server `wtmp` will hold many login lines  
And your `faillog` permissions may be tighter than these  

The rule to take away  
A log is written by a program that is running  
If that program is not writing to disk there is no log  
And what was never written is not proof it never happened  
