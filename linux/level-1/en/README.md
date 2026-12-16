# Linux from zero

## What you can do at the end of this level

You can sit down at a Linux machine and read it without memorising commands  
Move through the file tree and read `ls -l` field by field  
Know who owns a file and who is allowed to do what with it  
See what is running now and stop a process without breaking anything  
Find what is actually filling the disk  
Pull the line you want out of a large file in one command  
Write a script that runs on its own at a time you set  
And reach the cause of a fault by settling one layer at a time, not by guessing

Plain Egyptian Arabic in the Arabic tree and this English mirror written as English  
And every command output here is real, from a machine I ran it on

Arabic version: [لينكس من الصفر](https://github.com/ahmed-diaa1/linux-from-zero)  

A full path for someone starting from nothing in Linux. The idea first, in full, then a lab you run on your own machine and watch happen.  

This is the second path after [networking from zero](https://github.com/ahmed-diaa1/networking-from-zero-en), and it stands on its own, but someone starting from nothing gets more out of it after the networking one.  

## Who this is for

Someone who can turn a machine on and has no idea why it works. It assumes you have never opened a terminal and that you do not know a single command. It assumes one thing: you have a machine running Linux, or a machine where you can install Linux or run it in a virtual machine.  

## Chapter shape

Every chapter opens with a situation from real work  
Then the command and its real output  
Then what that output proves and what it does not  
Then the case where the same command lies  
And it closes with an exercise whose answer sits hidden underneath  

## Chapters

- 1 [The terminal and the files](01-terminal.md): move around the file tree and read `ls -l` field by field
- 2 [Permissions and ownership](02-permissions.md): understand `rwx`, work out the numbers, and know who owns what
- 3 [Processes and signals](03-processes.md): see what is running now, stop a process politely, and read exit codes
- 4 [Users and sudo](04-users.md): know who you are on the system, why root is dangerous, and what `sudo` actually does
- 5 [Packages and PATH](05-packages.md): install a program from the repository and understand how the shell finds the command you typed
- 6 [Services and systemd](06-systemd.md): start a service, understand the difference between start and enable, and read its logs
- 7 [Storage and disks](07-storage.md): find what is actually full, and understand the difference between `df`, `du` and inodes
- 8 [Text and pipes](08-text.md): join commands together and pull what you want out of a file in one line
- 9 [bash scripts and cron](09-scripting.md): write a script that runs by itself and schedule it
- 10 [Diagnosis method](10-troubleshooting.md): a ladder that settles a Linux problem without guessing

## Chapter labs

Every chapter has a lab of its own in the same folder: the commands, the output, and what to do when your output differs

- [Chapter 1 lab: where you are standing](01-terminal-lab.md)
- [Chapter 2 lab: who is allowed to open this file](02-permissions-lab.md)
- [Chapter 3 lab: start a process, stop it politely, read what it left](03-processes-lab.md)
- [Chapter 4 lab: who you are here, and what you cannot do](04-users-lab.md)
- [Chapter 5 lab: the program is installed and the command is still not found](05-packages-lab.md)
- [Chapter 6 lab: a service that should be up and is not](06-systemd-lab.md)
- [Chapter 7 lab: the disk says there is space and the write fails](07-storage-lab.md)
- [Chapter 8 lab: one line that answers the question](08-text-lab.md)
- [Chapter 9 lab: a script that works the first time and fails the second](09-scripting-lab.md)
- [Chapter 10 lab: the service will not start and four layers say why](10-troubleshooting-lab.md)

## The lab

- [Level one lab: a slow server and a disk filling up](lab-01-the-slow-server.md): a ticket in four steps and a four line report

## How to use it

Read the whole chapter before you run the lab. The lab is not an exam where you hunt for the answer, it is written out in full: the command, what each part of it does, the output you should see, and what that output proves.  

Every step is written so nothing is left for you to guess, and where the output differs from machine to machine there is a line telling you which part will change on yours and why.  

Commands are written as they are typed in a terminal on Linux. On Windows, run them inside WSL so the names match the chapters, because Windows commands are completely different.  

Some labs need administrative rights and you will find `sudo` in front of the command in those cases. Do not run a command with administrative rights before you have read what it does.  

## About the output in these chapters

Every command output in these chapters is real output from a Linux machine I ran the exercises on, not written from imagination. Anywhere I could not run the command I described it in prose and did not put fake output in a code block.  

There are things I could not run in my environment and you will find them in the chapters as steps you run yourself with a description of what you will see:  

- `crontab`: not installed in my environment, so I have no real output for it. Chapter 9 explains the file's shape and its lines and the steps are yours to run
- `systemctl` and `journalctl`: they do not work on my box because the init system there is not systemd. Their real failure output is in chapter 6, because the failure itself is a lesson, but what appears on your machine after the command succeeds is something I have not seen, so I will not claim it as output
- `ping` and `traceroute`: they do not work in my environment, so you will not find output attributed to them

So numbers like the user name or your disk size will differ and that is normal. What matters is that you understand the shape of the output and the meaning of each field, not that the numbers match.  

## What this path does not cover

This is a fundamentals path, not a systems administration path. It does not cover hardening, SELinux or AppArmor, containers, building a kernel, or setting up production servers. Those deserve their own path.  

## After this path

Finish the ten chapters and run the exercises and you know how to diagnose a Linux machine that is not working: where to look, with which command, in which order. That is what you need before anything else in security, because most of what you will work on afterwards is a Linux machine somewhere.  
