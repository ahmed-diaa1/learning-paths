# 3 The network address that changes at every hop

Chapter lab: [03-arp-lab.md](03-arp-lab.md)  

## The situation

Packets leave your machine and nobody sees them on the network  
The router says the address is right and the machine says the link is up  
And the thing that actually gets fixed here is one small table  

## The command and its output

```
ip neigh
```

Real output  

```
172.20.0.1 dev eth0 lladdr de:ad:be:ef:ba:be DELAY
```

## What it proves and what it does not

What it proves  
The machine knows the hardware address of the gateway `172.20.0.1`  
What it holds is `de:ad:be:ef:ba:be`  
State `DELAY` means the entry is a little old and the system is preparing to ask again  

What it does not prove  
It does not prove the gateway answers on IP  
It does not prove the table is complete  
This table is built by asking, not handed down by a server  

ARP asks everyone on the local network  
Whoever owns the address answers  
And the asker keeps the answer for minutes, then asks again  

## What breaks it

This table lies in two cases  
First, if the machine at that address replaced its network card and its hardware address changed while the table still holds the old one  
Then you keep sending to something absent until the entry ages out and the question repeats  

Second, and worse  
If someone on the same network answers in place of the real machine with a forged ARP reply  
the table updates and the machine sends everything to their hardware address  
That attack has a name, spoofing, and it leaves no trace in your table  

## Exercise

Read your neighbour table  
Then find the default gateway and confirm the hardware address in the table belongs to it  

<details>
<summary>Answer</summary>

```
ip route | head -2; ip neigh
```

Real output  

```
default via 172.20.0.1 dev eth0 
172.20.0.0/16 dev eth0 proto kernel scope link src 172.20.6.228 
172.20.0.1 dev eth0 lladdr de:ad:be:ef:ba:be DELAY
```

The gateway in the default route is `172.20.0.1`  
And the table holds an entry for that same address on the same interface  
So the hardware address the machine actually hands frames to is that one  
If the table were entirely empty the machine has not asked yet, or the network does not allow the question  

</details>
