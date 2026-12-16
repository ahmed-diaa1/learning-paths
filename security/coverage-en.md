# Coverage map: security

This file says every topic that belongs to security in a complete course  
Where each one is covered across the five levels  
What has no chapter is written here as it is  
And what was not run on this machine is marked as theory  

## How the map was built

From published sources that were read  
The Security+ blueprint with its five domains and their weights  
The security parts of the Linux and networking blueprints  
A full university security sequence from MIT  
The offensive blueprints from OSCP and PNPT  
And the NIST NICE framework that names the work itself  

The rule  
Anything that appears in two of those sources and does not appear here is a gap  
And a gap gets written down  

## The five levels

| Level | The capability you leave with |
| --- | --- |
| 1 | Open a terminal, read output, use the tools |
| 2 | Someone reports a login incident and you reach the cause by measurement |
| 3 | You see a real weakness in a machine or a network and prove it |
| 4 | You fix it and show before and after |
| 5 | You run the whole assessment and write a report someone else can act on |

## Status

- covered: the chapter is in the full shape with real output
- thin: the chapter exists in the older shape
- missing: no chapter at all
- theory: explained with an exercise, not run on this machine

## The map

| # | Topic | Level | Chapter | Status | Source |
| --- | --- | --- | --- | --- | --- |
| 1 | Thinking before tools | 1 | 01-mindset.md | covered | 6.858 LEC 1 |
| 2 | Reconnaissance | 1 | 02-recon.md | covered | PNPT |
| 3 | Ports | 1 | 03-ports.md | covered | N+ 4.0 |
| 4 | Authentication from the outside | 1 | 04-auth.md | covered | S+ 4.0 |
| 5 | SSH | 1 | 05-ssh.md | covered | Linux+ 2.0 |
| 6 | Attack surface | 1 | 06-surface.md | covered | S+ 2.0 |
| 7 | The web from the outside | 1 | 07-web.md | covered | 6.858 LEC 13 |
| 8 | Logs | 1 | 08-logs.md | covered | S+ 4.0 |
| 9 | The incident | 1 | 09-incident.md | covered | S+ 4.0 |
| 10 | The review | 1 | 10-audit.md | covered | S+ 5.0 |
| 11 | Privilege from the inside | 2 | 01-sudo.md | covered | Linux+ 2.0 |
| 12 | Authentication from the inside | 2 | 02-pam.md | covered | Linux+ 2.0 |
| 13 | File integrity | 2 | 03-integrity.md | covered | Linux+ 2.0 |
| 14 | The periodic check | 2 | 04-cadence.md | covered | S+ 4.0 |
| 15 | Cryptography | 3 | 01-encryption.md | thin | S+ 1.0 |
| 16 | Logs at speed | 3 | 02-logs-fast.md | thin | S+ 4.0 |
| 17 | Outbound connections | 3 | 03-outbound.md | thin | N+ 4.0 |
| 18 | Is the file what was installed | 3 | 04-is-the-file-what-was-installed.md | thin | Linux+ 2.0 |
| 19 | Mount options | 3 | 05-mount-options.md | thin | Linux+ 2.0 |
| 20 | A checksum is not identity | 3 | 06-checksum-is-not-identity.md | thin | S+ 1.0 |
| 21 | Who can become root | 3 | 07-who-can-become-root.md | thin | Linux+ 2.0 |
| 22 | The baseline | 4 | 01-baseline.md | thin | S+ 4.0 |
| 23 | Sessions | 4 | 02-sessions.md | thin | S+ 4.0 |
| 24 | Reading the hardening | 5 | 01-read-the-hardening.md | thin | S+ 3.0 |
| 25 | What gets recorded | 5 | 02-what-gets-recorded.md | thin | S+ 4.0 |
| 26 | Secrets in the environment | 5 | 03-secrets-in-environment.md | thin | 6.858 LEC 5 |
| 27 | Who is listening | 5 | 04-who-listens.md | thin | N+ 4.0 |
| 28 | Permission audit | 5 | 05-permission-audit.md | thin | Linux+ 2.0 |
| 29 | Secrets on disk | 5 | 06-secrets-on-disk.md | thin | S+ 1.0 |

## Gaps with no chapter

| # | Topic | The source that requires it | Status |
| --- | --- | --- | --- |
| 30 | Threat modelling | 6.858 LEC 1 | missing |
| 31 | Buffer overflows and exploitation | 6.858 LEC 3 | missing |
| 32 | Privilege separation | 6.858 LEC 4 | missing |
| 33 | Isolation and containers | 6.858 LEC 5 | missing |
| 34 | The web security model, XSS and CSRF | 6.858 LEC 13 | missing |
| 35 | Secure channels | 6.858 LEC 16 | missing |
| 36 | Certificates and PKI | 6.858 LEC 17 | missing |
| 37 | User authentication and MFA | 6.858 LEC 18 | missing |
| 38 | Symmetric and asymmetric cryptography | 3 | 08-crypto-in-your-hands.md | covered |
| 39 | Key management | S+ 1.4 | missing |
| 40 | Identity and access management | S+ 4.6 | missing |
| 41 | Vulnerability management and scanning | S+ 4.3 | missing |
| 42 | Malware and ransomware | S+ 2.0 | missing |
| 43 | Social engineering and phishing | S+ 2.2 | missing |
| 44 | Security architecture and segmentation | S+ 3.0 | missing |
| 45 | Cloud security | S+ 3.0 | missing |
| 46 | Mobile and IoT security | S+ 3.0 | missing |
| 47 | Change management | S+ 1.3 | missing |
| 48 | Risk assessment and governance | S+ 5.0 | missing |
| 49 | Compliance and regulation | S+ 5.0 | missing |
| 50 | The incident response lifecycle | S+ 4.0 | missing |
| 51 | Forensics | S+ 4.0 | missing |
| 52 | Alerting and monitoring | S+ 4.4 | missing |
| 53 | Security awareness | S+ 5.6 | missing |
| 54 | Active Directory exploitation | OSCP | missing |
| 55 | Pivoting and tunnelling | OSCP | missing |
| 56 | Test methodology and reporting | PNPT | missing |
| 57 | Business continuity and recovery | S+ 5.0 | missing |

## Theory-only topics on this machine

| # | Topic | Why it is theory | The exercise you run on your machine |
| --- | --- | --- | --- |
| 58 | Cracking passwords | the tools are not installed | run hashcat against a hash you hold |
| 59 | auditd | it is not installed | record a command and read the record |
| 60 | Attacking a real network | it needs a lab | build a lab with two machines |
| 61 | Forensics | it needs a disk to analyse | take a disk image and work it |
| 62 | Firewalling the host | it needs root | write one rule and test it |
| 63 | Intercepting the network | it needs rights on the interface | take a capture and read it |

## Coverage per certification

One certification is counted here: CompTIA Security+ SY0-701
The list was read from CompTIA's own exam objectives PDF, extracted with `pdftotext` and the numbering checked against the domain table in the same file
Twenty eight objectives across five domains

The rule for counting is the one the rest of this map uses: an objective counts as covered only when a chapter in this path teaches it with a command and output you can run
This path is built around reading a machine and proving what it says, so the objectives about running a security programme are the ones left uncovered, and they are named by number rather than described

| Domain | Objectives | Covered |
| --- | --- | --- |
| 1.0 General Security Concepts | 4 | 1 |
| 2.0 Threats, Vulnerabilities and Mitigations | 5 | 1 |
| 3.0 Security Architecture | 4 | 2 |
| 4.0 Security Operations | 9 | 5 |
| 5.0 Security Program Management and Oversight | 6 | 2 |
| Total | 28 | 11 |

| Certification | Covered | Total | Percentage | The uncovered numbers |
| --- | --- | --- | --- | --- |
| Security+ SY0-701 | 11 | 28 | 39% | 1.1 1.2 1.3 2.1 2.2 2.3 2.4 3.1 3.4 4.1 4.2 4.5 4.7 5.1 5.3 5.4 5.6 |

What the covered ones are
- 1.4 cryptography: the encryption chapter, the signature chapter, and two hashes of one password
- 2.5 mitigation: closing what is not needed and finding what is open without your knowledge
- 3.2 security principles applied to infrastructure: the hardening values read straight off the machine
- 3.3 protecting data: encryption at rest and the mount options that decide before permissions do
- 4.3 vulnerability management activities: the periodic check and the package verification
- 4.4 alerting and monitoring: the two log chapters
- 4.6 identity and access management: the sudoers and PAM chapters
- 4.8 incident response: four steps in order on a small incident
- 4.9 data sources for an investigation: the log chapters again
- 5.2 risk management: asset, threat, weakness and risk in the first chapter
- 5.5 audits and assessments: the audit chapter and the permission audit

What the uncovered ones are about, one line each
- 1.1 control categories, 1.2 fundamental concepts, 1.3 change management: policy, and this path has no chapter on policy
- 2.1 threat actors, 2.2 vectors, 2.3 vulnerability types, 2.4 indicators of malicious activity: the vocabulary of threats, which needs a detection lab this path does not have
- 3.1 architecture models, 3.4 resilience and recovery: design rather than measurement
- 4.1 securing computing resources, 4.2 hardware and data implications, 4.5 modifying enterprise capabilities, 4.7 automation and orchestration: enterprise tools, none of which exist on the machine this path was written on
- 5.1 governance, 5.3 third party risk, 5.4 compliance, 5.6 awareness: the programme around security rather than the machine

## Sources

- CompTIA Security+ SY0-701 Objectives: https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-security-sy0-701-exam-objectives-(6-0).pdf
- CompTIA Network+ N10-009 Objectives: https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-(4-0)-(1).pdf
- CompTIA Linux+ XK0-005 Objectives: https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-linux-xk0-005-exam-objectives-(3-0).pdf
- Cisco CCNA 200-301 Exam Topics: https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301-CCNA-v1.1.pdf
- MIT 6.858 Computer Systems Security: https://css.csail.mit.edu/6.858/
- OffSec PEN-200: https://www.offsec.com/courses/pen-200/
- TCM PNPT: https://certifications.tcm-sec.com/pnpt/
- NIST NICE Framework: https://www.nist.gov/itl/applied-cybersecurity/nice/nice-framework-resource-center

## What this map says plainly

The gaps here are the part that turns a reader into someone who does security work  
Cryptography, key management, identity, vulnerability management, response and governance  
And the map is updated as each level is written  
