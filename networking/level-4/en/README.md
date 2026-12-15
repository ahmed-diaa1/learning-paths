# Networking level four

Arabic version: [الشبكات المستوى الرابع](https://github.com/ahmed-diaa1/networking-level-four)  

The fourth level after [level three](https://github.com/ahmed-diaa1/networking-level-three-en). That one went inside the handshake and the counters; this one looks at the name on the server, the largest packet size, and concurrency.  

## Chapters

- 1 [One address, several names](01-sni-vhost.md): point the name yourself and see the difference between SNI and Host
- 2 [The largest size](02-mtu-mss.md): read MTU and MSS and understand why a connection hangs
- 3 [Concurrency](03-concurrency.md): measure sequential and parallel requests and tell concurrency from parallelism

## What this level does not cover yet

Three chapters, fewer than the levels before it, and the gap is not that the subject is finished. It is that some things cannot be measured on the machine I run on:  

- `curl --http3` is not supported by the libcurl installed here, and the real error is `the installed libcurl version doesn't support this`, so there is no QUIC chapter with real output
- `tcpdump` and `nmap` are not installed and cannot be installed because this machine has no administrative rights
- measuring loss on the wire needs a packet capture tool

Two chapters get written when those tools are available: one on QUIC and HTTP/3, and one on loss and retransmission with a real capture.  

## About the output

Every output here is real, from a machine I ran the exercises on. Your numbers will differ.  
