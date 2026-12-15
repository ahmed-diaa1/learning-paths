# 10 Trunking: more than one VLAN on one link

Chapter lab: [10-trunk-lab.md](10-trunk-lab.md)  

## The situation

Two switches with a single cable between them  
Two departments in each  
And the requirement is that both departments cross that cable  
Without seeing each other  

## The command and its output

These commands ran on the machine I am writing on  
Inside a namespace that holds rights over the network  

```
unshare -Urn sh -c '
ip link add veth0 type veth peer name veth1
ip link set veth0 up; ip link set veth1 up
for i in 10 20; do
  ip link add link veth0 name veth0.$i type vlan id $i
  ip link add link veth1 name veth1.$i type vlan id $i
  ip link set veth0.$i up; ip link set veth1.$i up
done
ip addr add 10.10.10.1/24 dev veth0.10; ip addr add 10.10.10.2/24 dev veth1.10
ip addr add 10.20.20.1/24 dev veth0.20; ip addr add 10.20.20.2/24 dev veth1.20
ip -br addr show | grep -E "veth[01]\."
ip -d link show veth1.10 | tail -1'
```

Real output  

```
veth0.10@veth0   UP             10.10.10.1/24 fe80::8c2:8aff:feb7:88d2/64 
veth1.10@veth1   UP             10.10.10.2/24 fe80::c68:3cff:fedc:a249/64 
veth0.20@veth0   UP             10.20.20.1/24 fe80::8c2:8aff:feb7:88d2/64 
veth1.20@veth1   UP             10.20.20.2/24 fe80::c68:3cff:fedc:a249/64 
    vlan protocol 802.1Q id 10 <REORDER_HDR> addrgenmode eui64 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 
```

## What it proves and what it does not

What it proves  
Both ends carry tag 10 on the same link  
Each VLAN has its own network and address on both ends  
And the physical link is one  

What it does not prove  
It does not prove the frame leaves the cable correctly tagged  
It does not prove the switch in the middle carries the same numbers  
And it does not prove the two departments cannot see each other  

One thing does prove separation  
That no interface on either end carries both in the same network  
And that is what the next step shows  

## The case where the command lies

After putting a wrong number on one end  

```
ip link add link veth1 name veth1.30 type vlan id 30
ip link set veth1.30 up
ip addr add 10.10.10.3/24 dev veth1.30
ip route show | grep 10.10
```

Real output  

```
10.10.10.0/24 dev veth0.10 proto kernel scope link src 10.10.10.1 
10.10.10.0/24 dev veth1.10 proto kernel scope link src 10.10.10.2 
10.10.10.0/24 dev veth1.30 proto kernel scope link src 10.10.10.3 
```

Three routes to the same network on three interfaces  
The table looks sound  
The wrong interface is up and addressed  
And the truth is that address sits on another VLAN  
Anyone reading only the table sees three healthy routes and not that one rides the wrong tag  

## What breaks it

First  
A native VLAN mismatch between the two ends  
Frames leave untagged and land in another VLAN  

Second  
MTU  
The tag takes four bytes  
And if the link is capped at exactly 1500, large packets break  

Third  
The count of numbers  
Set a number on one end and forget it on the other  
The interface stays UP and traffic does not cross  
And no state anywhere says a tag is missing in the middle  

## Exercise

Build one link between two ends  
Put VLAN 10 and VLAN 20 on both ends  
Show the tag on each end  
Then set a different number on one end  
And write three lines on what the state tells you and what it does not  

<details>
<summary>Answer</summary>

```
unshare -Urn sh -c '
ip link add veth0 type veth peer name veth1
ip link set veth0 up; ip link set veth1 up
for i in 10 20; do ip link add link veth0 name veth0.$i type vlan id $i; ip link add link veth1 name veth1.$i type vlan id $i; ip link set veth0.$i up; ip link set veth1.$i up; done
ip -d link show veth0.10 | tail -1
ip -d link show veth1.10 | tail -1
ip -d link show veth1.30 | tail -1'
```

Real output  

```
    vlan protocol 802.1Q id 10 <REORDER_HDR> addrgenmode eui64 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 
    vlan protocol 802.1Q id 10 <REORDER_HDR> addrgenmode eui64 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 
    vlan protocol 802.1Q id 30 <REORDER_HDR> addrgenmode eui64 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 
```

The three lines  
The state says every interface is up and addressed  
The state does not say whether the tags on the two ends agree  
And the tag is the only thing that says they are in the same department  

</details>
