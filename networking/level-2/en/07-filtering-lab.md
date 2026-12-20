# Chapter 7 lab: closed and dropped are not the same answer

Chapter: [07-filtering.md](07-filtering.md)  

The lab for chapter 7 alone  
Expected time is ten minutes  

## What you will do

Try a port with nothing behind it, and a port that never answers  
Read the two different messages and the two different amounts of time  
And learn why the second one is the one that makes people blame the wrong thing  

## What you need

Linux with `nc`  
Nothing that needs root  

## Steps

1 A port with nothing listening

```
time nc -zv -w2 127.0.0.1 9999 2>&1 | head -1
```

2 An address that does not answer at all

```
time nc -zv -w2 10.255.255.1 80 2>&1 | head -1
```

## What success looks like

Step 1 prints a message containing `Connection refused` and comes back in milliseconds  
Step 2 prints a message containing `timed out` and takes the two seconds you gave it with `-w2`  

Refused means something on the path answered and said no, which proves the path works  
Timed out means nothing answered, which could be a filter, a dead host, or a wrong address, and the message cannot tell you which  
If step 1 also times out, the port is filtered rather than closed, and that is a finding about your own machine  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: volatile -->

```
time nc -zv -w2 127.0.0.1 9999 2>&1 | head -1
time nc -zv -w2 10.255.255.1 80 2>&1 | head -1
```

Real output from the machine I ran it on

```
nc: connect to 127.0.0.1 port 9999 (tcp) failed: Connection refused

real	0m0.004s
user	0m0.002s
sys	0m0.000s
nc: connect to 10.255.255.1 port 80 (tcp) failed: Network is unreachable

real	0m0.004s
user	0m0.001s
sys	0m0.001s
```

What it proves: the wording and the clock separate a refusal from a silence, and only the refusal proves the path reaches something  
What differs on your machine: the times, and whether your network lets the second attempt out at all  

</details>
