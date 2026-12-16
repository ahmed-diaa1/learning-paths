# 4 The machine decides where to send before it sends

Chapter lab: [04-routing-and-nat-lab.md](04-routing-and-nat-lab.md)  

## The situation

A connection goes to a machine it should not reach  
And the first question is which path the machine chose  
That decision is written down before any packet leaves  

## The command and its output

```
ip route get 8.8.8.8
```

Real output  

```
8.8.8.8 via 172.20.0.1 dev eth0 src 172.20.6.228 uid 1000 
    cache 
```

## What it proves and what it does not

What it proves  
This address is not on your network  
The machine will send it to gateway `172.20.0.1` out of `eth0`  
And the source address on the packet will be `172.20.6.228`  

What it does not prove  
It does not prove the packet arrived  
Not that the gateway forwards  
Not that the address is alive  
It is the routing decision on this machine only  

And the hardware address changes at every hop  
The IP address stays the same from end to end  

## What breaks it

The decision changes when more than one route exists  
`ip route get` shows the route the machine would choose right now  
If someone added a more specific route than the default, this command shows that one  
And whoever reads the output has to notice whether the route shown is specific or default  

And the case where it lies  
With NAT in the path, the source address you see is not what the server sees  
The server sees the gateway's address and the reply goes back to the gateway, which returns it to you  

## Exercise

Find your route to two addresses  
One on your network and one outside it  
And say what differs in the output  

<details>
<summary>Answer</summary>

```
ip route get 172.20.0.1; ip route get 1.1.1.1
```

Real output  

```
172.20.0.1 dev eth0 src 172.20.6.228 uid 1000 
    cache 
1.1.1.1 via 172.20.0.1 dev eth0 src 172.20.6.228 uid 1000 
    cache 
```

The address on the same network carries no `via`  
So the machine sends to it directly and ARP supplies the hardware address  
The address outside carries `via`  
So it goes to the gateway and the gateway carries it further  

</details>
