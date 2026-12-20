# Chapter 6 lab: a tool that returns a failure code and nothing else

Chapter: [06-ping-silent-failure.md](06-ping-silent-failure.md)  

The lab for chapter 6 alone  
Expected time is ten minutes  

## What you will do

Run `ping` and read its exit code when it prints nothing at all  
Then read the one file under `proc` that decides whether the machine answers pings, and see that it does not explain this failure  

## What you need

Linux with `ping`, `cat`  
Nothing that needs root  

## Steps

1 Run ping and keep its output and its code apart

```
ping -c 1 -W 2 1.1.1.1 > /tmp/lab/ping.out 2>&1
echo "exit=$?"
wc -c < /tmp/lab/ping.out
```

2 Read the setting that decides whether this machine answers pings

```
cat /proc/sys/net/ipv4/icmp_echo_ignore_all
```

## What success looks like

Step 1 prints an exit code that is not 0, and a byte count of zero, which is the silent failure the chapter is about  
Step 2 prints `0`, meaning the machine would answer a ping addressed to it  

On the machine I ran this on the exit code was `2` and the file was empty, so the tool failed without saying why, and the setting in step 2 was not the cause  
That leaves the usual suspects: the command needs a capability this account does not have, or the network drops ICMP  
`ping -c 1 127.0.0.1` separates them: if the loopback answers, the tool works and the network is dropping the rest  

If step 1 prints an exit code of 0 and a byte count above zero, your ping works and the chapter's silent case is one you will have to look for elsewhere  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: not-reproducible -->

<!-- labcheck: needs /tmp/lab -->

This output depends on state an earlier chapter created, and the steps above assume it is there

```
ping -c 1 -W 2 1.1.1.1 > /tmp/lab/ping.out 2>&1; echo "exit=$?"; wc -c < /tmp/lab/ping.out
cat /proc/sys/net/ipv4/icmp_echo_ignore_all
```

Real output from the machine I ran it on

```
exit=2
0
0
```

What it proves: an exit code with no output is still a finding, and the file that looks like the explanation often is not the cause  
What differs on your machine: whether ping works at all, and the size of the output  

</details>
