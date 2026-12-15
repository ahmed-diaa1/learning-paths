# Level two lab: after a login incident, review the privilege path

## The ticket

After a suspicious login attempt on a server  
A short review is wanted on four items  
Privilege, authentication, file integrity, and the periodic check  

## Step 1: Privilege

```
ls -l /etc/sudoers; ls /etc/sudoers.d | wc -l
```

Real output  

```
-r--r----- 1 root root 1671 Aug  3  2022 /etc/sudoers
1
```

## Step 2: Authentication

```
ls /etc/pam.d | wc -l; grep -l "pam_unix" /etc/pam.d/* 2>/dev/null | wc -l
```

Real output  

```
20
7
```

## Step 3: File integrity

```
dpkg -V coreutils > /tmp/v.txt 2>&1; echo exit=$?; wc -l < /tmp/v.txt
```

Real output  

```
exit=0
248
```

## Step 4: The periodic check

```
command -v cron crontab systemctl; ls /etc/cron.daily | wc -l
```

Real output  

```
/usr/bin/systemctl
6
```

## The analysis

The privilege file is protected with nothing added from outside  
Authentication holds twenty files with seven using the standard module  
Package verification exits zero with 248 lines, all of them missing documentation  
And scheduling has one tool present with six scripts  

What goes in the report  
Privilege and authentication are acceptable at the level readable without administrative rights  
File integrity shows no change in code  
And the periodic check is the weak item, because the scheduling tool itself cannot operate  

## Lab exercise

Run the four steps on your machine  
Write a four line report  
Each line carrying the item, the figure and the verdict  

<details>
<summary>Answer</summary>

The report shape  

Privilege: the file's permission, the count of added files, the verdict  
Authentication: the file count, how many use the standard module, the verdict  
File integrity: the code, the line count, the kind of differences  
Periodic check: which tools exist, the script count, whether they actually run  

And the difference between a weak report and a strong one is that every line carries a figure from a command that ran  
And the verdict hangs on the figure rather than on a feeling  

</details>
