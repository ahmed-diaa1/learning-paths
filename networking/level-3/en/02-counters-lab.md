# Chapter 2 lab: counters that climb on their own, and what they are counting

Chapter: [02-counters.md](02-counters.md)  

The lab for chapter 2 alone  
Expected time is fifteen minutes  

## What you will do

Read the interface counters and the connection counters, send traffic, read both again, and see that they answer different questions  

## What you need

Linux with `cat`, `grep`, `curl`  
Nothing that needs root  

## Steps

1 The interface counters

```
grep -E 'eth0|lo' /proc/net/dev | head -2
```

2 The connection counters

```
awk '/^Tcp:/ {if (++n==1) {for(i=2;i<=NF;i++) h[i]=$i} else {for(i=2;i<=NF;i++) if (h[i]=="ActiveOpens" || h[i]=="InSegs" || h[i]=="RetransSegs") print h[i]"="$i}}' /proc/net/snmp
```

3 Send one request and read the connection counters again

```
curl -s -o /dev/null https://example.com/
awk '/^Tcp:/ {if (++n==1) {for(i=2;i<=NF;i++) h[i]=$i} else {for(i=2;i<=NF;i++) if (h[i]=="ActiveOpens" || h[i]=="InSegs" || h[i]=="RetransSegs") print h[i]"="$i}}' /proc/net/snmp
```

## What success looks like

Step 1 prints one line per interface with received and transmitted bytes in columns  
Step 2 prints three named TCP counters  
Step 3 prints the same three with `ActiveOpens` higher, because you opened a connection  

The interface counters count bytes on the wire and the connection counters count events in the protocol, and a rise in one without the other is a fact worth explaining  
If your interface line has more than one `eth` entry, pick the one your traffic uses, which `ip route` names  
A counter that goes backwards means the interface was reset, and that is not a small thing to notice  

## Mark yourself

<details>
<summary>Answer</summary>

```
grep -E 'eth0|lo' /proc/net/dev | head -2
awk '/^Tcp:/ {if (++n==1) {for(i=2;i<=NF;i++) h[i]=$i} else {for(i=2;i<=NF;i++) if (h[i]=="ActiveOpens" || h[i]=="InSegs" || h[i]=="RetransSegs") print h[i]"="$i}}' /proc/net/snmp
```

Real output from the machine I ran it on

```
    lo:       0       0    0    0    0     0          0         0        0       0    0    0    0     0       0          0
ActiveOpens=0
InSegs=0
RetransSegs=0
```

What it proves: two families of counters describe two layers, both are cumulative, and only the difference between two readings means anything  
What differs on your machine: every number, because they count from boot  

</details>
