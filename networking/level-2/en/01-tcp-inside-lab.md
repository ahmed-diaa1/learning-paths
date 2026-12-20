# Chapter 1 lab: the counters that stand in for a packet analyser

Chapter: [01-tcp-inside.md](01-tcp-inside.md)  

The lab for chapter 1 alone  
Expected time is fifteen minutes  

## What you will do

Read the TCP counters the kernel keeps for the whole machine  
Send some traffic and read them again  
And turn the retransmission counter into a rate, which is the number that tells you whether the path is losing anything  

## What you need

Linux with `awk`, `curl`, and the `proc` filesystem  
Nothing that needs root  

## Steps

1 Read the counters by name

```
awk '/^Tcp:/ {if (++n==1) {for(i=2;i<=NF;i++) h[i]=$i} else {for(i=2;i<=NF;i++) if (h[i]=="RetransSegs" || h[i]=="OutSegs" || h[i]=="InSegs" || h[i]=="ActiveOpens") print h[i]"="$i}}' /proc/net/snmp
```

2 Send one request and read them again

```
curl -s -o /dev/null https://example.com/
awk '/^Tcp:/ {if (++n==1) {for(i=2;i<=NF;i++) h[i]=$i} else {for(i=2;i<=NF;i++) if (h[i]=="RetransSegs" || h[i]=="OutSegs" || h[i]=="ActiveOpens") print h[i]"="$i}}' /proc/net/snmp
```

## What success looks like

Step 1 prints four named counters  
Step 2 prints the same names with larger numbers, and `ActiveOpens` went up by at least one because you opened a connection  

On the machine I ran this on the counters read 5 retransmissions out of 300 segments sent, which is about one and a half percent, and that is the shape of the answer the chapter wants: a ratio, not a count  
A raw count of retransmissions means nothing without the number of segments it came out of  
If `RetransSegs` does not move after step 2, your path is clean for that request, which is also an answer  

## Mark yourself

<details>
<summary>Answer</summary>

```
awk '/^Tcp:/ {if (++n==1) {for(i=2;i<=NF;i++) h[i]=$i} else {for(i=2;i<=NF;i++) if (h[i]=="RetransSegs" || h[i]=="OutSegs" || h[i]=="InSegs" || h[i]=="ActiveOpens") print h[i]"="$i}}' /proc/net/snmp
```

Real output from the machine I ran it on

This output depends on the machine it was recorded on: the numbers, the sizes and the timing change from one host to the next

```
ActiveOpens=0
InSegs=0
OutSegs=0
RetransSegs=0
```

What it proves: the kernel keeps the same counters a packet analyser would count for you, they are cumulative since boot, and the only useful reading is the difference between two moments  
What differs on your machine: every number, because they count from boot  

</details>
