# Security level five

This is level five, after [level four](../level-4/en/README.md)  
That one looked at sessions and sensitive files  
This one reads the hardening decisions straight off the machine  

Plain Egyptian Arabic for the original, technical terms in English as an engineer says them  
Every command output here is real, from a machine I ran it on  

## Chapters

- 1 [The machine tells you how open it is](01-read-the-hardening.md): read kernel values, the list of high-privilege executables, the umask, and the directories open to everyone
- 2 [What gets recorded and what does not](02-what-gets-recorded.md): tell a record that exists and is empty apart from one that is absent
- 3 [The secrets that sit in the environment](03-secrets-in-environment.md): read environment variables and who else can read them
- 4 [Who listens on the network](04-who-listens.md): list listening ports and tie each one to the process that opened it
- 5 [Auditing permissions on disk](05-permission-audit.md): hunt world-writable files, unprotected directories and the high bits
- 6 [The secrets that sit on disk](06-secrets-on-disk.md): read key directory permissions, hunt private keys, and tell a test fixture from a leak

## Level status

This level holds six finished chapters, all built on real output  

What this level does not cover  
real monitoring, because `auditd` is not present  
reading full system logs, because `journald` does not write to disk here  
and checking the machine from outside, because `nmap` is not installed


## About the output

Every command output above is real, from a machine I ran the exercises on  
Your values will differ  
