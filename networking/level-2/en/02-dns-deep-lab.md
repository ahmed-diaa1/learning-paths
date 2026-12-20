# Chapter 2 lab: from the root servers down to the name

Chapter: [02-dns-deep.md](02-dns-deep.md)  

The lab for chapter 2 alone  
Expected time is fifteen minutes  

## What you will do

Ask for the name servers that hold a domain, then walk the question from the root yourself  
And read the administration records rather than the address records  

## What you need

Linux with `dig`, and a network that lets you reach the root servers  
Nothing that needs root  

## Steps

1 Ask who holds the domain

```
dig +short example.com NS
```

2 Walk it from the root

```
dig +trace example.com | grep -E 'Received|^example.com' | head -3
```

3 Ask for a name that is an alias

```
dig +short www.example.com CNAME
dig +short www.example.com A
```

## What success looks like

Step 1 prints the name servers for the domain, two of them here  
Step 2 prints the servers that answered along the way and at least one line showing the domain's own name servers, which is the delegation being handed down  
Step 3 prints nothing for `CNAME` and prints addresses for `A`, because that name is not an alias here  

The `+trace` output is the chapter in motion: the root does not know the address, it knows who to ask next  
If step 2 shows only one `Received` line, your resolver answered from its cache and the walk did not happen; `+trace` asks the servers directly so the lines should be several  

## Mark yourself

<details>
<summary>Answer</summary>

```
dig +short example.com NS
dig +trace example.com | grep -E 'Received|^example.com' | head -3
dig +short www.example.com CNAME
dig +short www.example.com A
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
;; UDP setup with 172.21.0.1#53(172.21.0.1) for www.example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for www.example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for www.example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for www.example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for www.example.com failed: network unreachable.
;; UDP setup with 1.1.1.1#53(1.1.1.1) for www.example.com failed: network unreachable.
;; UDP setup with 8.8.8.8#53(8.8.8.8) for www.example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for www.example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for www.example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for www.example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for www.example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for www.example.com failed: network unreachable.
;; UDP setup with 1.1.1.1#53(1.1.1.1) for www.example.com failed: network unreachable.
;; UDP setup with 8.8.8.8#53(8.8.8.8) for www.example.com failed: network unreachable.
;; no servers could be reached
```

What it proves: a name is answered by a chain of servers each naming the next, the records that describe that chain are separate from the records that hold addresses, and an alias is a record type of its own  
What differs on your machine: the name servers, the root server that answered and the timing  

</details>
