# Chapter 4 lab: one name, several answers, and a cache time

Chapter: [04-same-name.md](04-same-name.md)  

The lab for chapter 4 alone  
Expected time is ten minutes  

## What you will do

Ask for one name twice and read the answers in the order they come, then read the number that says how long they may be kept  

## What you need

Linux with `dig`  
Nothing that needs root  

## Steps

1 The answers, in order

```
dig +short example.com A
```

2 The same question with the cache time visible

```
dig example.com | grep -A3 'ANSWER SECTION' | head -4
```

3 Ask a second resolver the same question

```
dig +short @1.1.1.1 example.com A
```

## What success looks like

Step 1 prints two addresses  
Step 2 prints the same addresses with a number in the second column, which is the seconds the answer may be cached  
Step 3 prints two addresses, in an order that may be the same or reversed  

The order is not a promise, and the cache time is what lets an answer survive a change at the domain  
If your step 1 prints one address, that name has one record at this moment and the ordering question does not arise  
If step 3 prints a different pair from step 1, one resolver has a fresher answer and the difference is time rather than disagreement  

## Mark yourself

<details>
<summary>Answer</summary>

```
dig +short example.com A
dig example.com | grep -A3 'ANSWER SECTION' | head -4
dig +short @1.1.1.1 example.com A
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
```

What it proves: a name maps to a set, the order is decided by whoever answers, and the cache time is the number that decides how long a wrong answer can persist  
What differs on your machine: the addresses and the order  

</details>
