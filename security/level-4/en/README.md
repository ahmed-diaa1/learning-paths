# Security level four

Arabic version: [الأمن المستوى الرابع](https://github.com/ahmed-diaa1/security-level-four)  

The fourth level after [level three](https://github.com/ahmed-diaa1/security-level-three-en). That one encrypted a file and read a log; this one builds a baseline of fingerprints and asks who is on the machine.  

## Chapters

- 1 [A baseline](01-baseline.md): save fingerprints of a directory, compare with one command, and see what changed
- 2 [Sessions](02-sessions.md): ask who is in now, who came before, and why those are three questions and not one

## What this level does not cover yet

Two chapters, and the reason the level is this size is that the tools that would widen it are not on the machine I run on:  

- `auditd` is not installed, so there is no chapter on audit rules
- `fail2ban` is not installed, so there is no chapter on automatic blocking
- `hashcat` and `john` are not present and cannot be installed, because this machine has no administrative rights

## About the output

Every output here is real, from a machine I ran the exercises on.  
