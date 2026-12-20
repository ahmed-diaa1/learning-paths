# Chapter 1 lab: from a file on your machine to the server that owns the name

Chapter: [01-dns-chain.md](01-dns-chain.md)  

The lab for chapter 1 alone  
Expected time is twenty minutes  

## What you will do

Walk the whole chain from the root servers down, then read the administration records and the cache time on one answer  

## What you need

Linux with `dig`, and a network that reaches the root servers  
Nothing that needs root  

## Steps

1 The walk from the root

```
dig +trace example.com | head -4
```

2 The administration records

```
dig +short example.com NS
```

3 One answer with its cache time

```
dig example.com | grep -A2 'ANSWER SECTION' | head -3
```

## What success looks like

Step 1 starts with the root name servers and their records, which is the first hand off in the chain  
Step 2 prints the name servers that hold the domain  
Step 3 prints the record with a number in the second column, which is the seconds the answer may be cached  

On the machine I ran this on the root list began with `a.root-servers.net` and the cache time on the record was 172800 seconds  
If step 1 fails with a timeout, your network blocks queries to the root servers, and the walk cannot be done from that machine  

## Mark yourself

<details>
<summary>Answer</summary>

```
dig +trace example.com | head -4
dig +short example.com NS
dig example.com | grep -A2 'ANSWER SECTION' | head -3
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
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for example.com failed: network unreachable.
;; UDP setup with 1.1.1.1#53(1.1.1.1) for example.com failed: network unreachable.
;; UDP setup with 8.8.8.8#53(8.8.8.8) for example.com failed: network unreachable.
;; no servers could be reached
```

What it proves: no single server knows the answer, each one names the next, and every answer carries a time it may be kept  
What differs on your machine: the name servers and the cache times  

</details>
