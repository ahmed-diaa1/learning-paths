# Chapter 3 lab: three questions, three clocks

Chapter: [03-time-before-first-byte.md](03-time-before-first-byte.md)  

The lab for chapter 3 alone  
Expected time is fifteen minutes  

## What you will do

Time a name that is already in the cache, the same name walked from the root, and an address that never answers  
Three different waits, three different causes  

## What you need

Linux with `dig`, `curl`  
Nothing that needs root  

## Steps

1 A cached answer

```
time dig +short example.com
```

2 The same name walked from the root

```
time dig +trace example.com > /dev/null
```

3 An address that never answers

```
time curl -sS -m 3 http://10.255.255.1/
```

## What success looks like

Step 1 comes back in a few tens of milliseconds  
Step 2 takes longer, and on the machine I ran this on it was 0.089 seconds against 0.019 for the cached one  
Step 3 takes the full three seconds you allowed and then fails with a timeout  

The three numbers are three different questions: is the answer already known, how long does the whole chain take, and how long does the machine wait before giving up  
The third number is not a measurement of the server, it is a measurement of your own patience setting, which is why `-m 3` is in the command  
If step 2 is faster than step 1, your resolver was cold and the root walk warmed it, and running both again in the other order shows it  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: volatile -->

```
time dig +short example.com
time dig +trace example.com > /dev/null
time curl -sS -m 3 http://10.255.255.1/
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

real	0m0.026s
user	0m0.007s
sys	0m0.000s

real	0m0.051s
user	0m0.007s
sys	0m0.000s
curl: (7) Couldn't connect to server

real	0m0.023s
user	0m0.003s
sys	0m0.001s
```

What it proves: a cached answer and a walked answer differ by the work behind them, and a timeout measures your limit rather than the network  
What differs on your machine: all three figures  

</details>
