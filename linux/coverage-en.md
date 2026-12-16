# Coverage map: Linux

This file says every topic that belongs to Linux in a complete course  
Where each one is covered across the five levels  
What has no chapter is written here as it is  
And what was not run on this machine is marked as theory  

## How the map was built

From published sources that were read, not from my own sense of the subject  
A full university operating systems sequence  
The certification blueprints that define what the field tests  
And the workforce framework that names the work  

The rule  
Anything that appears in two of those sources and does not appear here is a gap  
And a gap gets written down  

## The five levels

| Level | The capability you leave with |
| --- | --- |
| 1 | Open a terminal, read output, use the tools |
| 2 | Someone says the server is down or slow and you reach the cause by measurement |
| 3 | You see a real weakness in the machine and prove it |
| 4 | You fix it and show before and after |
| 5 | You run the whole assessment and write a report someone else can act on |

## Status

- covered: the chapter is in the full shape with real output
- thin: the chapter exists in the older, shorter shape
- missing: no chapter at all
- theory: explained with an exercise, not run on this machine

## The map

| # | Topic | Level | Chapter | Status | Source |
| --- | --- | --- | --- | --- | --- |
| 1 | The terminal and basic commands | 1 | 01-terminal.md | covered | LFCS Essential Commands |
| 2 | Permissions and ownership | 1 | 02-permissions.md | covered | LFCS Users and Groups |
| 3 | Processes | 1 | 03-processes.md | covered | CS162 LEC 3 |
| 4 | Users and groups | 1 | 04-users.md | covered | Linux+ 2.0 |
| 5 | Packages | 1 | 05-packages.md | covered | Linux+ 1.0 |
| 6 | Services and systemd | 1 | 06-systemd.md | covered | LFCS Operations |
| 7 | Storage from the outside | 1 | 07-storage.md | covered | LFCS Storage |
| 8 | Text processing | 1 | 08-text.md | covered | Linux+ 3.0 |
| 9 | Scripting | 1 | 09-scripting.md | covered | Linux+ 3.0 |
| 10 | Troubleshooting method | 1 | 10-troubleshooting.md | covered | Linux+ 4.0 |
| 11 | The kernel and its version | 2 | 01-kernel.md | covered | LFCS Operations |
| 12 | Memory | 2 | 02-memory.md | covered | CS162 LEC 14 |
| 13 | proc files | 2 | 03-proc.md | covered | LFCS Operations |
| 14 | Storage in detail | 2 | 04-storage-deep.md | covered | LFCS Storage |
| 15 | Load | 2 | 05-load.md | covered | Linux+ 4.0 |
| 16 | Wall clock against processor time | 2 | 06-real-time-vs-cpu-time.md | covered | CS162 LEC 10 |
| 17 | Services without systemd | 2 | 07-services-without-systemd.md | covered | LFCS Operations |
| 18 | One core and parallelism | 2 | 08-one-core-parallelism.md | covered | CS162 LEC 7 |
| 19 | File descriptors | 2 | 09-file-descriptors.md | covered | CS162 LEC 5 |
| 20 | Signals and exit codes | 2 | 10-signals-and-exit-codes.md | covered | CS162 LEC 4 |
| 21 | sysctl | 3 | 01-sysctl.md | thin | Linux+ 1.0 |
| 22 | proc statistics | 3 | 02-procstat.md | thin | CS162 LEC 14 |
| 23 | Namespaces | 3 | 03-namespaces.md | thin | Linux+ 3.0 |
| 24 | Packages from the inside | 3 | 04-packages-inside.md | thin | Linux+ 1.0 |
| 25 | sar and the archive | 4 | 01-sar.md | thin | Linux+ 4.0 |
| 26 | Running out of memory | 4 | 02-oom.md | thin | CS162 LEC 16 |
| 27 | cgroup limits | 5 | 01-cgroup-limits.md | thin | Linux+ 3.0 |
| 28 | The open file limit | 5 | 02-open-file-limit.md | thin | Linux+ 1.0 |
| 29 | When memory runs out | 5 | 03-memory-running-out.md | thin | CS162 LEC 16 |
| 30 | Disk and cache | 5 | 04-disk-and-cache.md | thin | LFCS Storage |
| 31 | Read a process | 5 | 05-read-a-process.md | thin | CS162 LEC 3 |
| 32 | Where the time comes from | 5 | 06-where-time-comes-from.md | thin | Linux+ 4.0 |

## Gaps with no chapter

| # | Topic | The source that requires it | Status |
| --- | --- | --- | --- |
| 33 | Boot and GRUB | LFCS Operations | missing |
| 34 | Writing a systemd unit | LFCS Operations | missing |
| 35 | journald and logs | Linux+ 1.0 | missing |
| 36 | Log rotation | Linux+ 1.0 | missing |
| 37 | LVM | LFCS Storage | missing |
| 38 | RAID | LFCS Storage | missing |
| 39 | Filesystem types and fstab | LFCS Storage | missing |
| 40 | Quotas | LFCS Storage | missing |
| 41 | NFS and sharing | LFCS Storage | missing |
| 42 | SELinux and AppArmor | Linux+ 2.0 | missing |
| 43 | Containers | Linux+ 3.0 | missing |
| 44 | Ansible and automation | Linux+ 3.0 | missing |
| 45 | cron and at | LFCS Operations | missing |
| 46 | Time synchronisation | LFCS Operations | missing |
| 47 | Network configuration from the host | LFCS Networking | missing |
| 48 | SSH server configuration | Linux+ 2.0 | missing |
| 49 | sudo and PAM on Linux | Linux+ 2.0 | missing |
| 50 | Kernel modules | LFCS Operations | missing |
| 51 | Backup and restore | Linux+ 1.0 | missing |
| 52 | perf and deeper performance work | Linux+ 4.0 | missing |
| 53 | Virtualisation | Linux+ 3.0 | missing |
| 54 | Advanced bash | Linux+ 3.0 | missing |
| 55 | Managing concurrency | CS162 LEC 8 | missing |

## Theory-only topics on this machine

| # | Topic | Why it is theory | The exercise you run on your machine |
| --- | --- | --- | --- |
| 56 | cgroup v2 without root | I could not create a cgroup | create one and cap its memory |
| 57 | systemd as PID 1 | this machine does not boot with systemd | list units on your machine |
| 58 | strace | the tool is not installed | trace the syscalls of one process |
| 59 | Booting | it needs a restart | stop a service and watch what changes |
| 60 | RAID and LVM | they need disks | build a volume group on your machine |

## Coverage per certification

Two certifications are counted here: Linux+ from CompTIA and both exams of LPIC-1
Both lists were read from the publisher's own document rather than from memory
The CompTIA list comes from the exam objectives PDF, extracted with `pdftotext` and the numbering checked against the domain table printed in the same file
The LPIC-1 topics come from LPI's published objectives page for exam 101 and exam 102, version 5.0

The rule for counting: an objective counts as covered only when a chapter in this path teaches it with a command and output you can run
A topic that is only mentioned does not count, and an objective with no chapter is named by its number

### CompTIA Linux+ XK0-005

| Domain | Objectives | Covered |
| --- | --- | --- |
| 1.0 System Management | 7 | 6 |
| 2.0 Security | 5 | 3 |
| 3.0 Scripting, Containers and Automation | 5 | 3 |
| 4.0 Troubleshooting | 5 | 4 |
| Total | 22 | 16 |

| Certification | Covered | Total | Percentage | The uncovered numbers |
| --- | --- | --- | --- | --- |
| Linux+ XK0-005 | 16 | 22 | 73% | 1.5 2.3 2.4 3.3 3.4 4.2 |

What each uncovered number needs
- 1.5 networking tools: the networking path covers this one, the Linux path has no chapter for it
- 2.3 firewalls: needs root, and there is no chapter
- 2.4 remote connectivity: the security path has the SSH chapter, this path does not
- 3.3 Git: no chapter
- 3.4 infrastructure as code: no chapter
- 4.2 network resource troubleshooting: the networking path covers this one

### LPIC-1 101-500 and 102-500

Counted at topic granularity, which is the level LPI publishes weights at, so one row is one numbered topic
Objective 104.4 is listed by LPI as removed and is not counted

| Exam | Topics | Covered | Percentage | The uncovered topics |
| --- | --- | --- | --- | --- |
| 101-500 | 23 | 12 | 52% | 101.1 101.3 102.2 102.3 102.5 102.6 103.6 103.7 103.8 104.2 104.7 |
| 102-500 | 19 | 7 | 37% | 105.1 106.1 106.2 106.3 107.3 108.3 108.4 109.1 109.2 109.3 109.4 110.3 |

The figures in one line
Linux+ 16 of 22 objectives, LPIC-1 exam 101 12 of 23 topics, exam 102 7 of 19 topics

What explains the shape
The path is built on diagnosis and measurement, so it covers files, permissions, processes, packages, storage, services, time and logging well
What it does not cover is the administration around them: boot managers, printers, mail, X11, RPM on a Debian machine, and the network configuration the networking path owns

## Sources

- CompTIA Linux+ XK0-005 Objectives: https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-linux-xk0-005-exam-objectives-(3-0).pdf
- CompTIA A+ 220-1102 Objectives: https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-a-220-1102-exam-objectives-(4-0).pdf
- LPI LPIC-1 Exam 101 Objectives: https://www.lpi.org/our-certifications/exam-101-objectives/
- LPI LPIC-1 Exam 102 Objectives: https://www.lpi.org/our-certifications/exam-102-objectives/
- LPI LFCS domains: https://www.stephane-robert.info/en/docs/linux/certifications/lfcs/essential-skills/
- Berkeley CS162 Operating Systems: https://cs162.org/
- MIT 6.033 Computer System Engineering: https://web.mit.edu/6.033/www/
- NIST NICE Framework: https://www.nist.gov/itl/applied-cybersecurity/nice/nice-framework-resource-center

## What this map says plainly

The gaps here are the things that separate a reader from a working administrator  
LVM, RAID, SELinux, containers and automation  
And the map is updated as each level is written  
