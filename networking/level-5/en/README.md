# Networking level five

## What you can do at the end of this level

You can follow a name from a file on your machine to the server that owns it  
Read TTL, CNAME and NXDOMAIN, and see whether validation happens at all  
Truncate a reply yourself and watch the cut flag and the retry over TCP  
Time the wait before the first byte in three different cases  
See who actually reads your query  
Tell an open port from a refused one from a silent one without a scanner  
And reach the cause of a silent failure from one file under proc

Plain Egyptian Arabic in the Arabic tree and this English mirror written as English  
And every command output here is real, from a machine I ran it on

This is level five, after [level four](../level-4/en/README.md)  
That one went inside the handshake, the frame size and concurrency  
This one drops below HTTP entirely and asks who turned the name into an address  

Plain Egyptian Arabic for the original, technical terms in English as an engineer says them  
Every command output here is real, from a machine I ran it on  

## Chapters

- 1 [A name to an address is not one step](01-dns-chain.md): walk the DNS chain from a file on your machine to the server that owns the name, and read TTL, CNAME, NXDOMAIN and validation
- 2 [The answer that does not fit](02-truncation.md): truncate a reply yourself, read the cut flag, and watch the TCP retry
- 3 [The time spent before the first byte](03-time-before-first-byte.md): time a cached query, a fresh one, and a dead server
- 4 [Who sees your query](04-who-sees-your-query.md): send part of your address with the query and see who actually validates signatures
- 5 [Finding out whether a port is open, without a scanner](05-port-check-without-a-scanner.md): try ports from a shell and tell open, refused and silent apart
- 6 [A tool that returns a failure code and nothing else](06-ping-silent-failure.md): reach the cause of a silent failure from one file under `/proc`

## Level status

This level holds six finished chapters, all built on real output  
And whatever I could not measure is stated in its own place inside the chapter  

What this level does not cover  
packet measurement on the wire, because `tcpdump` is not installed and cannot be  
a full port scan, because `nmap` is not present  
and `curl --http3`, which the installed build does not support


## About the output

Every command output above is real, from a machine I ran the exercises on  
Your numbers will differ  
