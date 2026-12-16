# Networking level two

## What you can do at the end of this level

You can go inside a connection and measure it without a packet analyser  
Read the send window, the round trip time and the retransmissions  
Read where the time went: the name, the connection, the certificate, the first byte  
Read a whole certificate chain and know when verification breaks  
See IPv6 on your machine and know why most machines still do not use it  
Tell a closed port from one that drops the packet  
And put every tool on one case and come out with a decision

Plain Egyptian Arabic in the Arabic tree and this English mirror written as English  
And every command output here is real, from a machine I ran it on

Arabic version: [الشبكات المستوى التاني](https://github.com/ahmed-diaa1/networking-level-two)  

The second level after [networking from zero](https://github.com/ahmed-diaa1/networking-from-zero-en). That one explains the idea from the start; this one goes inside the connection itself, measures it and reads the numbers.  

## Who this is for

Someone who finished the first level or has the same background: they know what an address, a port, a route and a certificate are, and they want to understand what happens inside a connection once it opens.  

## Chapter shape

Every chapter opens with a situation from real work  
Then the command and its real output  
Then what that output proves and what it does not  
Then the case where the same command lies  
And it closes with an exercise whose answer sits hidden underneath  

## Chapters

- 1 [The connection from the inside](01-tcp-inside.md): read the send window, the round trip time and the retransmissions without a packet analyser
- 2 [Name resolution from the root](02-dns-deep.md): walk the question from the root servers to the domain and read the administration records
- 3 [Time inside a request](03-timing.md): separate the name from the connection from the certificate from the first byte
- 4 [The certificate and the chain](04-chain.md): read the whole chain and understand when verification breaks
- 5 [The new address](05-ipv6.md): see IPv6 on your machine and why most machines still do not use it
- 6 [Ports from outside](06-port-forwarding.md): how a service inside the house shows up on the internet and why sometimes it cannot
- 7 [Filtering](07-filtering.md): the difference between a closed port and dropped packets
- 8 [Advanced triage](08-advanced-triage.md): every tool in one case

## The lab

- [Level two lab: thirty seconds before the page opens](lab-01-thirty-seconds.md): one ticket, four measurements, a three line answer

## How to use it

Read the whole chapter before the lab. Every lab is written out in full with the command, the output, and what that output proves, and anything I could not run in my environment says so and you run it yourself.  

## About the output

Every output here is real, from a machine I ran the exercises on. Tools that are not installed there are named as steps you run yourself with no output attributed to them: `nmap`, `iptables`, `nft`, `tcpdump`. Your numbers will differ, and the shape and the meaning are what matter.  
