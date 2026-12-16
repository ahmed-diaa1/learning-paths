# 2 Two addresses that look alike and one of them is far away

Chapter lab: [02-ip-and-subnets-lab.md](02-ip-and-subnets-lab.md)  

## The situation

Two machines hold similar addresses and one cannot reach the other  
Everyone assumes they are on the same network  
And the difference is not in the address, it is in the mask beside it  

## The command and its output

```
ip -br addr; ip route
```

Real output  

```
lo               UNKNOWN        127.0.0.1/8 ::1/128 
eth0             UP             172.20.6.228/16 
default via 172.20.0.1 dev eth0 
172.20.0.0/16 dev eth0 proto kernel scope link src 172.20.6.228 
```

## What it proves and what it does not

What it proves  
The address is `172.20.6.228` with mask `/16`  
The network the machine knows by itself is `172.20.0.0/16`  
Everything else goes to the gateway `172.20.0.1`  

What it does not prove  
It does not prove the gateway answers  
It does not prove the address is not duplicated elsewhere  
This line describes the machine's configuration only  

And the arithmetic that decides it  

```
python3 -c "
import ipaddress
n=ipaddress.ip_network('172.20.6.228/16', strict=False)
print('network', n.network_address)
print('broadcast', n.broadcast_address)
print('netmask', n.netmask)
print('hosts', n.num_addresses-2)
print('8.8.8.8 in it', ipaddress.ip_address('8.8.8.8') in n)
"
```

Real output  

```
network 172.20.0.0
broadcast 172.20.255.255
netmask 255.255.0.0
hosts 65534
8.8.8.8 in it False
```

## What breaks it

The mask decides who is a neighbour and who is remote  
The common mistake is reading the first three numbers and declaring the same network  
With a `/24` mask this address would sit on `172.20.6.0/24`  
And the difference between `/16` and `/24` is 65 thousand machines against 254  

And the case where the command lies  
`ip -br addr` shows the address but not whether a second machine claims the same one  
Two machines with one address behave as if all is well and then collide on the wire  

## Exercise

Take your machine's address and write the network it sits on if the mask changed from `/16` to `/24`  
Then say whether the default gateway stays inside that network or falls outside  

<details>
<summary>Answer</summary>

```
python3 -c "
import ipaddress
for p in ('172.20.6.228/16','172.20.6.228/24'):
    n=ipaddress.ip_network(p, strict=False)
    print(p, '->', n.network_address, 'gateway inside:', ipaddress.ip_address('172.20.0.1') in n)
"
```

Real output  

```
172.20.6.228/16 -> 172.20.0.0 gateway inside: True
172.20.6.228/24 -> 172.20.6.0 gateway inside: False
```

With `/16` the gateway sits inside the network and the machine reaches it directly  
With `/24` the gateway falls outside and the machine needs a route to it  
Which is exactly how one machine reaches and another does not, with the same address  

</details>
