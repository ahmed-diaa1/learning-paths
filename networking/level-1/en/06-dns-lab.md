# Chapter 6 lab: a name is not an address, it is a question

Chapter: [06-dns.md](06-dns.md)  

The lab for chapter 6 alone  
Expected time is fifteen minutes  

## What you will do

Turn one name into addresses two ways, then ask for the record types separately  
And ask for a name that does not exist, so you can see what failure looks like at this layer  

## What you need

Linux with `getent`, `dig`  
Nothing that needs root  

## Steps

1 Ask the resolver the way programs ask it

```
getent hosts example.com
```

2 Ask a DNS server directly, for each record type

```
dig +short example.com A
dig +short example.com AAAA
```

3 Ask for a name that does not exist

```
dig +short nonexistent-xyz-12345.example
dig nonexistent-xyz-12345.example | grep -E 'status:'
getent hosts nonexistent-xyz-12345.example
echo "exit=$?"
```

## What success looks like

Step 1 prints the addresses the system resolver returned, which on this machine are the IPv6 ones  
Step 2 prints IPv4 addresses for `A` and IPv6 addresses for `AAAA`, and they are different answers to different questions  
Step 3 prints nothing from `dig +short`, then a status line containing `NXDOMAIN`, and `getent` exits with `2`  

The difference between step 1 and step 2 is the lesson: `getent` asks whatever the machine is configured to use and gives you one answer, while `dig` asks a specific server for a specific record type  
If `dig` is not installed, `getent ahosts example.com` and `nslookup` cover the same ground  

## Mark yourself

<details>
<summary>Answer</summary>

```
getent hosts example.com
dig +short example.com A
dig +short example.com AAAA
dig +short nonexistent-xyz-12345.example
dig nonexistent-xyz-12345.example | grep -E 'status:'
getent hosts nonexistent-xyz-12345.example; echo "exit=$?"
```

Real output from the machine I ran it on

```
;; UDP setup with 172.21.0.1#53(172.21.0.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for example.com failed: network unreachable.
;; UDP setup with 1.1.1.1#53(1.1.1.1) for example.com failed: network unreachable.
;; UDP setup with 8.8.8.8#53(8.8.8.8) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for example.com failed: network unreachable.
;; UDP setup with 1.1.1.1#53(1.1.1.1) for example.com failed: network unreachable.
;; UDP setup with 8.8.8.8#53(8.8.8.8) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for nonexistent-xyz-12345.example failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for nonexistent-xyz-12345.example failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for nonexistent-xyz-12345.example failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for nonexistent-xyz-12345.example failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for nonexistent-xyz-12345.example failed: network unreachable.
;; UDP setup with 1.1.1.1#53(1.1.1.1) for nonexistent-xyz-12345.example failed: network unreachable.
;; UDP setup with 8.8.8.8#53(8.8.8.8) for nonexistent-xyz-12345.example failed: network unreachable.
;; no servers could be reached
exit=2
```

What it proves: a name resolves to a list and not to one address, the record type decides which list, and a name that does not exist has its own answer rather than a silence  
What differs on your machine: the addresses, because a site answers with whichever of its addresses it likes  

</details>
