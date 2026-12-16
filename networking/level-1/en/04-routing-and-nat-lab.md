# Chapter 4 lab: the decision before the packet leaves

Chapter: [04-routing-and-nat.md](04-routing-and-nat.md)  

The lab for chapter 4 alone  
Expected time is ten minutes  

## What you will do

Read the routing table  
Ask the kernel which route it would use for two different destinations  
And see that a private address leaving your machine is not protection, it is a translation somebody else performs  

## What you need

Linux with `ip`  
Nothing that needs root, and the NAT part cannot be shown without it  

## Steps

1 Read the table

```
ip -4 route
```

2 Ask for the decision on a public address

```
ip route get 8.8.8.8
```

3 Ask for the decision on an address in your own network

```
ip route get "$(ip -4 -br addr show scope global | awk '{print $3}' | cut -d/ -f1)"
```

## What success looks like

Step 1 prints a `default via` line and one line for each network you are directly on  
Step 2 prints the gateway, the interface and the source address  
Step 3 prints a line with no gateway, because the destination is on the same link and needs no router  

The word `src` in both answers is the address the packet will carry, and that is the address the other side would see if nothing translated it  
I cannot show you the translation itself: reading the NAT rules needs root, and this machine has none, so the chapter explains the rule shape and your machine shows the counters  

## Mark yourself

<details>
<summary>Answer</summary>

```
ip -4 route
ip route get 8.8.8.8
```

Real output from the machine I ran it on

```
default via 172.20.0.1 dev eth0 
172.20.0.0/16 dev eth0 proto kernel scope link src 172.20.64.121 
8.8.8.8 via 172.20.0.1 dev eth0 src 172.20.64.121 uid 1000 
```

What it proves: routing is a lookup that happens before anything is sent, a destination on your own link needs no gateway, and the source address is chosen by the kernel from the route  
What differs on your machine: the addresses and whether you have a default route at all  

</details>
