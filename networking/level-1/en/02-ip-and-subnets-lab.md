# Chapter 2 lab: work out the network by hand, then check it

Chapter: [02-ip-and-subnets.md](02-ip-and-subnets.md)  

The lab for chapter 2 alone  
Expected time is fifteen minutes  

## What you will do

Take one address with a prefix and work out the network, the broadcast address and how many hosts fit  
Check your arithmetic against the machine  
Then look at an address that is on the same shape and on a different network  

## What you need

Linux with `python3` and `ip`  
Nothing that needs root  

## Steps

1 Work out one subnet

```
python3 -c "
import ipaddress
n = ipaddress.ip_network('192.168.10.37/26', strict=False)
print('network', n.network_address, 'broadcast', n.broadcast_address, 'hosts', n.num_addresses - 2)
print('mask', n.netmask, 'prefix', n.prefixlen)
"
```

2 Ask the machine what network it is on and by what mask

```
ip -br addr show scope global
ip route | grep 'scope link'
```

3 Ask which way one far address goes

```
ip route get 1.1.1.1
```

## What success looks like

Step 1 prints `192.168.10.0` as the network, `192.168.10.63` as the broadcast, and `62` usable hosts  
Step 2 shows your own address with its prefix and the `scope link` route that names the same network  
Step 3 prints the gateway and the source address  

The number of usable hosts is two less than the block, because the first address is the network and the last is the broadcast  
If your step 1 answer differs, count the bits: a `/26` leaves 6 bits for hosts, and 2 to the 6 is 64 addresses  

## Mark yourself

<details>
<summary>Answer</summary>

```
python3 -c "
import ipaddress
n = ipaddress.ip_network('192.168.10.37/26', strict=False)
print('network', n.network_address, 'broadcast', n.broadcast_address, 'hosts', n.num_addresses - 2)
print('mask', n.netmask, 'prefix', n.prefixlen)
"
ip route get 1.1.1.1
```

Real output from the machine I ran it on

```
network 192.168.10.0 broadcast 192.168.10.63 hosts 62
mask 255.255.255.192 prefix 26
1.1.1.1 via 172.20.0.1 dev eth0 src 172.20.7.214 uid 1000 
    cache 
```

What it proves: the mask is what turns an address into a network, the arithmetic is checkable, and the machine answers the same question its own way through the routing table  
What differs on your machine: your own addresses  

</details>
