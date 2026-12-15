# 9 VLANs: splitting a network on the same cable

Chapter lab: [09-vlan-lab.md](09-vlan-lab.md)  

## The situation

Two departments on one switch  
Accounting says a machine from the other department reached its files  
And the first question in that situation is not who did it  
It is whether those two are on one network or two  

## The command and its output

These commands ran on the machine I am writing on  
Inside a namespace that holds rights over the network  
Which is why the priority here is not switches alone  

```
unshare -Urn sh -c '
ip link add veth0 type veth peer name veth1
ip link set veth0 up; ip link set veth1 up
ip link add link veth0 name veth0.10 type vlan id 10
ip link add link veth0 name veth0.20 type vlan id 20
ip link set veth0.10 up; ip link set veth0.20 up
ip addr add 10.10.10.1/24 dev veth0.10
ip addr add 10.20.20.1/24 dev veth0.20
ip -d link show veth0.10
ip route get 10.10.10.9'
```

Real output  

```
13: veth0.10@veth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether 2e:3a:c4:7b:df:c7 brd ff:ff:ff:ff:ff:ff promiscuity 0 minmtu 0 maxmtu 65535 
    vlan protocol 802.1Q id 10 <REORDER_HDR> addrgenmode eui64 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 
10.10.10.9 dev veth0.10 src 10.10.10.1 uid 0 
    cache 
```

And the three errors that appear when you get it wrong  

```
ip link add link veth0 name bad type vlan id 4095
Error: 8021q: Invalid VLAN id.
ip link add link veth0 name dup type vlan id 10
Error: 8021q: VLAN device already exists.
ip link add link lo name lo.10 type vlan id 10
RTNETLINK answers: Operation not permitted
```

## What it proves and what it does not

What it proves  
The interface veth0.10 carries an 802.1Q tag numbered 10  
Each VLAN interface has its own address and its own network  
And routing knows which interface to leave through  

What it does not prove  
It does not prove the switch at the other end is passing the same numbers  
And it does not prove nobody can cross between them  
If the host itself holds both, then the host is the crossing point  

The last permitted number is 4094  
4095 is reserved for internal use  
Which is why the command refuses it  

## What breaks it

First  
A native VLAN mismatch between the switch and the host  
Frames leave untagged and land in another VLAN  

Second  
MTU  
The tag takes four bytes out of the frame  
If the limit is exactly 1500 on the link carrying the tag  
large packets are fragmented or dropped  

Third  
Treating interfaces as isolation  
Two VLAN interfaces on one host join those VLANs with no switch in between  

## The case where the command lies

`ip -br addr show` lists veth0.10 and veth0.20 as UP  
And that shape suggests the two departments are separate  
While both ride the same physical interface  
Anyone reading state without `ip -d link show`  
sees neither the tag, nor the number, nor that they share one link  

And `ip link show` on the switch has nothing to do with what is on the host  
The two agree on the name and disagree on the value  

## Exercise

Build two VLAN interfaces on one link  
Put each in a different network  
Show with one command that both are working  
And with another that both sit on the same interface  
Then write two lines on why that is not real isolation  

<details>
<summary>Answer</summary>

```
unshare -Urn sh -c '
ip link add veth0 type veth peer name veth1
ip link set veth0 up; ip link set veth1 up
ip link add link veth0 name veth0.10 type vlan id 10
ip link add link veth0 name veth0.20 type vlan id 20
ip link set veth0.10 up; ip link set veth0.20 up
ip addr add 10.10.10.1/24 dev veth0.10
ip addr add 10.20.20.1/24 dev veth0.20
ip -br addr show | grep veth0.
ip -d link show veth0.20 | tail -1'
```

Real output  

```
veth0.10@veth0   UP             10.10.10.1/24 fe80::2c3a:c4ff:fe7b:dfc7/64 
veth0.20@veth0   UP             10.20.20.1/24 fe80::2c3a:c4ff:fe7b:dfc7/64 
    vlan protocol 802.1Q id 20 <REORDER_HDR> addrgenmode eui64 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65536 
```

The first command shows both are up and addressed  
The second shows both sit on veth0 and each carries its own tag  

And the two lines  
VLAN separation happens on the link, not on the host  
Any host holding both becomes the meeting point between them  
And real isolation needs the switch and the router as well  

</details>
