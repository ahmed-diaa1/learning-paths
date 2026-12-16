# Chapter 2 lab: the largest frame, and the number that follows from it

Chapter: [02-mtu-mss.md](02-mtu-mss.md)  

The lab for chapter 2 alone  
Expected time is ten minutes  

## What you will do

Read the MTU of your interface  
Work out the MSS that follows from it  
Then try to prove it with a ping that refuses to fragment, and see what this machine can and cannot show you  

## What you need

Linux with `ip`, `ping`  
Nothing that needs root  

## Steps

1 Read the MTU

```
ip link show eth0 | head -1
```

2 Work out the MSS

```
ip link show eth0 | grep -o 'mtu [0-9]*' | awk '{printf "mtu=%s mss=%s\n", $2, $2-40}'
```

3 Try to prove it with a full sized packet and no fragmentation

```
ping -c 1 -M do -s 1472 1.1.1.1; echo "exit=$?"
```

## What success looks like

Step 1 prints the interface line with `mtu 1500` in it  
Step 2 prints `mtu=1500 mss=1460`, because TCP and IP headers take forty bytes of the fifteen hundred  
Step 3 either succeeds, which proves a fifteen hundred byte packet gets through, or fails with a message about message size, which proves the path is smaller  

On the machine I ran this on step 3 printed nothing at all and exited 0, because ICMP does not leave this machine  
So the third step is one you run on your own machine, and the chapter says why: the measurement needs a packet to actually go out  
If your step 3 fails with `Frag needed and DF set`, the path between you and that address is smaller than your interface MTU, which is the case the chapter is about  

## Mark yourself

<details>
<summary>Answer</summary>

```
ip link show eth0 | head -1
ip link show eth0 | grep -o 'mtu [0-9]*' | awk '{printf "mtu=%s mss=%s\n", $2, $2-40}'
```

Real output from the machine I ran it on

```
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc pfifo_fast state UP mode DEFAULT group default qlen 1000
mtu=1500 mss=1460
```

What it proves: the MTU is a property of the interface, the MSS is derived from it by subtracting the headers, and the proof needs a packet that is allowed to fail rather than silently fragment  
What differs on your machine: the interface name, the MTU if you are on a tunnel, and whether ICMP works at all  

</details>
