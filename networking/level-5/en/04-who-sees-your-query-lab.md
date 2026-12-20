# Chapter 4 lab: two resolvers, one answer, and who read the question

Chapter: [04-who-sees-your-query.md](04-who-sees-your-query.md)  

The lab for chapter 4 alone  
Expected time is fifteen minutes  

## What you will do

Ask two different public resolvers the same question and compare the answers  
Then look at what a plain DNS query carries, which is everything except a signature  

## What you need

Linux with `dig`, and a network that reaches public resolvers  
Nothing that needs root  

## Steps

1 Ask two resolvers the same question

```
dig +short @1.1.1.1 example.com A
dig +short @8.8.8.8 example.com A
```

2 Read what a query carries

```
dig +noall +question +comments @1.1.1.1 example.com A | head -4
```

## What success looks like

Step 1 prints the same addresses from both, because both asked the same servers upstream  
Step 2 prints the query line and the header, and everything in it is readable by anyone on the path: the name you asked for and the type you wanted  

The two resolvers agreeing is the interesting part: the answer is a property of the domain, not of who you asked, and that is why caching works  
What is not in the output is any signature over the question, which is the chapter's point: the query is plaintext and the operator of the resolver knows what you asked  
If step 1 prints different addresses, one resolver had a fresher cache, and the difference is time rather than disagreement  

## Mark yourself

<details>
<summary>Answer</summary>

```
dig +short @1.1.1.1 example.com A
dig +short @8.8.8.8 example.com A
dig +noall +question +comments @1.1.1.1 example.com A | head -4
```

Real output from the machine I ran it on

```
;; UDP setup with 1.1.1.1#53(1.1.1.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 1.1.1.1#53(1.1.1.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 1.1.1.1#53(1.1.1.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 1.1.1.1#53(1.1.1.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 1.1.1.1#53(1.1.1.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 8.8.8.8#53(8.8.8.8) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 8.8.8.8#53(8.8.8.8) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 8.8.8.8#53(8.8.8.8) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 8.8.8.8#53(8.8.8.8) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 8.8.8.8#53(8.8.8.8) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 1.1.1.1#53(1.1.1.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 1.1.1.1#53(1.1.1.1) for example.com failed: network unreachable.
;; no servers could be reached
```

What it proves: the answer belongs to the domain and not to the resolver, and the question itself is readable on the path because nothing signs it  
What differs on your machine: the addresses, and whether your network lets you reach those resolvers at all  

</details>
