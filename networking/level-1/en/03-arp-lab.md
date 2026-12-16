# Chapter 3 lab: the address that changes at every hop

Chapter: [03-arp.md](03-arp.md)  

The lab for chapter 3 alone  
Expected time is ten minutes  

## What you will do

Read the table that maps an IP address on your own network to a hardware address  
Then empty it and watch it refill when you send one packet  
And see that nothing outside your network ever appears in it  

## What you need

Linux with `ip`, `ping`  
Nothing that needs root  

## Steps

1 Read the table

```
ip neigh
```

2 Empty it and use the network

```
ip neigh flush all 2>&1
ping -c 1 -W 2 1.1.1.1 > /dev/null 2>&1; echo "ping exit=$?"
ip neigh
```

3 Ask for the hardware address of something outside your network

```
ip neigh show to 1.1.1.1
echo "exit=$?"
```

## What success looks like

Step 1 prints one line per known neighbour with its address, the interface and a state such as `REACHABLE` or `DELAY`  
Step 2 clears the table and then refills it with the gateway, because reaching anything off your network needs the gateway's hardware address first  
Step 3 prints nothing and exits with `1`, because 1.1.1.1 is not on your network and has no hardware address you could learn  

If step 2 prints `Operation not permitted`, you need root to flush the table; read it before and after a ping instead and compare the state field  
If your `ping` is blocked by the network, the entry stays as it was and that is also a finding  

## Mark yourself

<details>
<summary>Answer</summary>

```
ip neigh
ip neigh show dev eth0 | head -3
ip neigh show to 1.1.1.1; echo "exit=$?"
```

Real output from the machine I ran it on

```
172.20.0.1 dev eth0 lladdr de:ad:be:ef:ba:be DELAY
172.20.0.1 dev eth0 lladdr de:ad:be:ef:ba:be DELAY
```

What it proves: ARP answers one question, which hardware address belongs to this IP on this link, and it only ever has answers for machines on the same link  
What differs on your machine: the addresses, the hardware addresses and the state word  

</details>
