# Coverage map: networking

This file says every topic that belongs to networking in a complete course  
Where each one is covered across the five levels  
What has no chapter yet is written here as it is  
And what I could not run on this machine is marked as theory with the exercise you run on yours  

## How the map was built

Not from my own sense of the subject  
It was built from published sources that were actually read  
A university networking sequence, an operating systems sequence and a security sequence  
The certification blueprints that define what the field tests  
And the workforce framework that names the work rather than the technology  

The rule I followed  
Anything that appears in two of those sources and does not appear here is a gap  
And a gap gets written down rather than hidden  

## The five levels

| Level | The capability you leave with |
| --- | --- |
| 1 | Open a terminal, read output, use the tools |
| 2 | Someone says the site is slow or the server is down and you reach the cause by measurement |
| 3 | You see a real weakness in a machine or a network and prove it |
| 4 | You fix the weakness and show before and after |
| 5 | You run the whole assessment and write a report someone else can act on |

## Status

- covered: the chapter is written in the full shape with real output
- thin: the chapter exists but still in the older, shorter shape
- missing: no chapter at all
- theory: explained with an exercise, not run on this machine

## The map

| # | Topic | Level | Chapter | Status | Source |
| --- | --- | --- | --- | --- | --- |
| 1 | Layers and models | 1 | 01-layers.md | covered | N+ 1.1 |
| 2 | IP addressing and subnets | 1 | 02-ip-and-subnets.md | covered | CCNA 1.6 |
| 3 | ARP and MAC | 1 | 03-arp.md | covered | N+ 1.4 |
| 4 | Routing and NAT | 1 | 04-routing-and-nat.md | covered | CCNA 3.1 |
| 5 | TCP, UDP and ports | 1 | 05-tcp-udp-ports.md | covered | CCNA 1.5 |
| 6 | DNS from the outside | 1 | 06-dns.md | covered | N+ 1.6 |
| 7 | HTTP and TLS from the outside | 1 | 07-http-tls.md | covered | N+ 1.7 |
| 8 | Troubleshooting method | 1 | 08-troubleshooting.md | covered | N+ 5.0 |
| 9 | TCP inside and the window | 2 | 01-tcp-inside.md | covered | CS144 |
| 10 | DNS in detail and recursion | 2 | 02-dns-deep.md | covered | CS144 |
| 11 | Timing at every step | 2 | 03-timing.md | covered | N+ 5.0 |
| 12 | The certificate chain | 2 | 04-chain.md | covered | 6.858 LEC 17 |
| 13 | IPv6 | 2 | 05-ipv6.md | covered | CCNA 1.8 |
| 14 | Port forwarding | 2 | 06-port-forwarding.md | covered | N+ 1.4 |
| 15 | Filtering and firewalls | 2 | 07-filtering.md | covered | N+ 4.0 |
| 16 | Advanced triage | 2 | 08-advanced-triage.md | covered | N+ 5.0 |
| 17 | Page time broken down | 2 | 09-page-time-broken-down.md | covered | N+ 5.0 |
| 18 | Connection reuse | 2 | 10-connection-reuse.md | covered | CS144 |
| 19 | The TLS handshake step by step | 3 | 01-tls-handshake.md | thin | 6.858 LEC 16 |
| 20 | Counters in the network | 3 | 02-counters.md | thin | N+ 3.0 |
| 21 | Measuring to prove a weakness | 3 | 03-measuring.md | thin | N+ 5.0 |
| 22 | One name on more than one server | 3 | 04-same-name.md | thin | CS144 |
| 23 | Cookies | 3 | 05-cookies.md | thin | 6.858 LEC 13 |
| 24 | Compression and caching | 3 | 06-compression-and-cache.md | thin | N+ 1.7 |
| 25 | Browser headers | 3 | 07-browser-headers.md | thin | 6.858 LEC 13 |
| 26 | Request bodies | 3 | 08-request-bodies.md | thin | 6.858 LEC 13 |
| 27 | Names and virtual hosts | 4 | 01-sni-vhost.md | thin | CS144 |
| 28 | MTU and MSS | 4 | 02-mtu-mss.md | thin | CCNA 1.4 |
| 29 | Concurrency and load | 4 | 03-concurrency.md | thin | N+ 2.0 |
| 30 | The whole DNS chain | 5 | 01-dns-chain.md | thin | CS144 |
| 31 | Truncation in DNS | 5 | 02-truncation.md | thin | CS144 |
| 32 | Time before first byte | 5 | 03-time-before-first-byte.md | thin | N+ 5.0 |
| 33 | Who sees your query | 5 | 04-who-sees-your-query.md | thin | 6.858 LEC 15 |
| 34 | A port check without a scanner | 5 | 05-port-check-without-a-scanner.md | thin | N+ 5.0 |
| 35 | Ping when it goes silent | 5 | 06-ping-silent-failure.md | thin | N+ 5.0 |
| 36 | VLANs on one link | 3 | 09-vlan.md | covered | CCNA 2.1 |
| 37 | Trunking between two ends | 3 | 10-trunk.md | covered | CCNA 2.2 |

## Theory-only topics on this machine

| # | Topic | Why it is theory | The exercise you run on your machine |
| --- | --- | --- | --- |
| 54 | Reading a capture with tcpdump | the tool is not on this machine | take a capture on your machine and read the first three packets |
| 55 | traceroute and mtr | ICMP is blocked on this machine | run mtr on your machine and compare the path |
| 56 | Measuring speed with iperf | it needs two ends | run iperf between two machines you hold |
| 57 | VLANs and switching | it needs a switch | build a VLAN on your switch or a simulator |
| 58 | Firewall rules with iptables | it needs root | write one rule and try to cross it |

## Coverage per certification

This table counts the numbered objectives from the certification document itself, not from memory  
The count is done by a script over the text extracted from the publisher's PDF  
An objective counts as covered only if a chapter teaches it with a command and real output  
An objective that is only mentioned, with no chapter, is counted as uncovered and named by number  

| Certification | Covered | Total | Percentage | The uncovered numbers |
| --- | --- | --- | --- | --- |
| CCNA 200-301 | 14 | 53 | 26% | 1.1 1.2 1.3 1.4 1.11 1.12 1.13 2.3 2.4 2.5 2.6 2.7 2.8 2.9 3.4 3.5 4.2 4.3 4.4 4.5 4.6 4.7 4.8 4.9 5.2 5.3 5.4 5.5 5.7 5.8 5.9 5.10 6.1 6.2 6.3 6.4 6.5 6.6 6.7 |
| Network+ N10-009 | 12 | 25 | 48% | 1.2 1.3 1.5 1.6 1.8 2.2 2.3 2.4 3.1 3.2 3.3 3.5 5.2 |

The headline in one line  
Networking: 26 objectives of 78 across the two blueprints  

What explains that figure  
The chapters so far are built around diagnosis and measurement  
What is missing is the part taught in a lab with switches and routers  
VLANs, OSPF, wireless and automation  
And each one is named above by its objective number  

The other certifications  
Linux+ and LPIC-1 are counted on the Linux map and Security+ on the security map  
Each of those tables says which document its objective list came from and names the numbers the path does not cover  

## Gaps with no chapter

| # | Topic | The source that requires it | Status |
| --- | --- | --- | --- |
| 38 | EtherChannel | CCNA 2.4 | missing |
| 39 | Wireless and 802.11 | CCNA 1.11 | missing |
| 40 | Dynamic routing and OSPF | CCNA 3.4 | missing |
| 41 | First hop redundancy | CCNA 3.5 | missing |
| 42 | DHCP end to end | CCNA 4.6 | missing |
| 43 | QoS | CCNA 4.7 | missing |
| 44 | SNMP, syslog and flow data | CCNA 4.4 | missing |
| 45 | Load balancers and CDNs | N+ 1.2 | missing |
| 46 | VPN and IPsec | CCNA 5.5 | missing |
| 47 | Cloud networking and VPCs | N+ 1.3 | missing |
| 48 | Automation, APIs and JSON | CCNA 6.5 | missing |
| 49 | SDN and controllers | CCNA 6.3 | missing |
| 50 | Segmentation | N+ 4.0 | missing |
| 51 | HTTP/3 and QUIC | CS144 | missing |
| 52 | DNSSEC, DoH and DoT | 6.858 LEC 15 | missing |
| 53 | Cabling and the physical layer | CCNA 1.3 | missing |

## Sources

- Cisco CCNA 200-301 Exam Topics: https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301-CCNA-v1.1.pdf
- CompTIA Network+ N10-009 Objectives: https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-(4-0)-(1).pdf
- CompTIA Security+ SY0-701 Objectives: https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-security-sy0-701-exam-objectives-(6-0).pdf
- CompTIA Linux+ XK0-005 Objectives: https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-linux-xk0-005-exam-objectives-(3-0).pdf
- LPI LFCS domains: https://www.stephane-robert.info/en/docs/linux/certifications/lfcs/essential-skills/
- Stanford CS144 Introduction to Computer Networking: https://cs144.github.io/
- MIT 6.033 Computer System Engineering: https://web.mit.edu/6.033/www/
- MIT 6.858 Computer Systems Security: https://css.csail.mit.edu/6.858/
- Berkeley CS162 Operating Systems: https://cs162.org/
- OffSec PEN-200: https://www.offsec.com/courses/pen-200/
- TCM PNPT: https://certifications.tcm-sec.com/pnpt/
- NIST NICE Framework: https://www.nist.gov/itl/applied-cybersecurity/nice/nice-framework-resource-center

## What this map says plainly

This map is the path itself  
The five levels and their capability come first  
Then what is actually covered with a command and real output  
Then the figures that make the promise checkable  
And the work list sits at the bottom  
Whatever gets written leaves the list and appears above  
