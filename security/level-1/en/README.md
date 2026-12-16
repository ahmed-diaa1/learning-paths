# Security from zero

## What you can do at the end of this level

You can look at a machine and see where it is exposed  
Understand the asset, the threat, the weakness and the risk before any command  
See what you give away from outside before anyone else looks  
Know who is listening on your machine and why that is the first question  
Tell encryption from a hash and see both with your own eyes  
Close what you do not need and find what is open without your knowledge  
Read headers and cookies and know the common kinds of weakness  
Know what gets logged and how to look at it  
Walk the steps of an incident in order when something real happens  
And run one full review of your own machine in one file

Plain Egyptian Arabic in the Arabic tree and this English mirror written as English  
And every command output here is real, from a machine I ran it on

Arabic version: [الأمن من الصفر](https://github.com/ahmed-diaa1/security-from-zero)  

A full path for someone starting from nothing in cyber security. The idea first, in full, then a lab you run on your own machine and watch happen.  

This is the third path, after [networking from zero](https://github.com/ahmed-diaa1/networking-from-zero-en) and [linux from zero](https://github.com/ahmed-diaa1/linux-from-zero-en). It stands on its own, but someone starting from nothing gets more out of it after those two.  

## Who this is for

Someone who can run a Linux machine and move around a terminal. It does not assume you have opened a scanning tool before or read a security book, and it does assume you know the basic commands from the second path.  

## One rule before anything else

Every exercise here runs on your own machine, or a machine you have permission to examine. Examining someone else's machine without permission is a crime almost everywhere, and it is not something that only happens in films. That is why every lab here is on your own machine and what runs inside it.  

## Chapter shape

Every chapter opens with a situation from real work  
Then the command and its real output  
Then what that output proves and what it does not  
Then the case where the same command lies  
And it closes with an exercise whose answer sits hidden underneath  

## Chapters

- 1 [Security is a decision, not a tool](01-mindset.md): understand asset, threat, vulnerability and risk before any command
- 2 [What you expose about yourself](02-recon.md): see what is revealed about you from outside before anyone else sees it
- 3 [Ports and services](03-ports.md): find what is listening on your machine and why that is the first question
- 4 [Identity and authentication](04-auth.md): understand the difference between encryption and a hash and see both with your own eyes
- 5 [SSH keys](05-ssh.md): make a key, protect your login with it, and understand what gets verified
- 6 [Shrinking the surface](06-surface.md): close what you do not need and find what is open without you knowing
- 7 [The web from the attacker's side](07-web.md): read headers and cookies and know the common types of vulnerability
- 8 [Logs and detection](08-logs.md): know what gets logged and how to look at it
- 9 [Incident response](09-incident.md): the order of steps when something real happens
- 10 [A full systematic audit](10-audit.md): put it all into one audit of your own machine

## Chapter labs

Every chapter has a lab of its own in the same folder: the commands, the output, and what to do when your output differs

- [Chapter 1 lab: three facts, three risks, no adjectives](01-mindset-lab.md)
- [Chapter 2 lab: what you give away before anyone asks](02-recon-lab.md)
- [Chapter 3 lab: what is listening, and which of it you put there](03-ports-lab.md)
- [Chapter 4 lab: a hash is not encryption, and the salt is why](04-auth-lab.md)
- [Chapter 5 lab: a key you make, and the mode that protects it](05-ssh-lab.md)
- [Chapter 6 lab: the files that run with someone else's power](06-surface-lab.md)
- [Chapter 7 lab: the headers a site sends, and the cookie it leaves](07-web-lab.md)
- [Chapter 8 lab: what gets written down, and who was here](08-logs-lab.md)
- [Chapter 9 lab: four steps in order, on a small incident you make yourself](09-incident-lab.md)
- [Chapter 10 lab: one audit, five readings, five lines](10-audit-lab.md)

## The lab

- [Level one lab: reviewing a server before handover](lab-01-the-review.md): a review in four items and a five line report

## How to use it

Read the whole chapter before you run the lab. The lab is not an exam where you hunt for the answer, it is written out in full: the command, what each part of it does, the output you should see, and what that output proves.  

Every step is written so nothing is left for you to guess, and where the output differs from machine to machine there is a line telling you which part will change on yours and why.  

Some labs need administrative rights and you will find `sudo` in front of the command.  

## About the output in these chapters

Every command output in these chapters is real output from a Linux machine I ran the exercises on, not written from imagination. Anywhere I could not run the command I described it in prose and did not put fake output in a code block.  

There are tools not installed in my environment that I could not run, and you will find them in the chapters as steps you run yourself with a description of what you will see: `nmap`, `hashcat`, `john` and `whois`. And if you were thinking a security path without `nmap` is incomplete, you are right. The tool is not on my box and the steps are written so you run them yourself, and there is no output attributed to them.  

## What this path does not cover

This is a fundamentals path, not a professional one. It does not cover full penetration testing, exploit development, malware analysis, advanced forensics, certifications, or methodologies like MITRE ATT&CK in detail. Those deserve their own path.  

## After this path

Finish the ten chapters and run the exercises and you know how to look at a machine and see where it is exposed, how to read a log and judge whether something is strange, and how to act when something happens, in order rather than in panic.  
