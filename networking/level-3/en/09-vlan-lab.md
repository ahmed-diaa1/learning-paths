# Chapter 9 lab: two networks on one link, and prove the difference

Chapter: [09-vlan.md](09-vlan.md)  

This is the lab for chapter nine alone  
It does not need the chapters after it  
Expected time is a quarter of an hour  

## What you will build

A link between two ends  
Two VLANs on it with different numbers  
Each with a different network  
And proof that each one works and that both ride the same link  

## What you need

Linux with iproute2  
And rights over the network  
If you are not root, use a namespace as the chapter does  

## Steps

1 Create the two ends  

```
unshare -Urn sh
ip link add veth0 type veth peer name veth1
ip link set veth0 up; ip link set veth1 up
```

2 Create VLAN 10  

```
ip link add link veth0 name veth0.10 type vlan id 10
ip link set veth0.10 up
ip addr add 10.10.10.1/24 dev veth0.10
```

3 Create VLAN 20  

```
ip link add link veth0 name veth0.20 type vlan id 20
ip link set veth0.20 up
ip addr add 10.20.20.1/24 dev veth0.20
```

4 Read the short state  

```
ip -br addr show | grep veth0.
```

5 Read the tag  

```
ip -d link show veth0.10 | tail -1
```

6 Try a number that is not allowed  

```
ip link add link veth0 name bad type vlan id 4095
```

## What success looks like

Both interfaces appear in the short state as UP  
Each carries an address from a different network  
The tag line says 802.1Q and the number you chose  
And the 4095 command returns an error, not a new interface  

If only one interface appears  
then the second command failed and you did not notice  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: not-reproducible -->

```
ip -br addr show | grep veth0.
ip -d link show veth0.10 | tail -1
ip link add link veth0 name bad type vlan id 4095
```

Expected output looks like this  

```
veth1@veth0      UP             fe80::a034:90ff:fe25:547c/64 
veth0@veth1      UP             fe80::7479:20ff:fee7:25c1/64 
veth0.10@veth0   UP             10.10.10.1/24 fe80::7479:20ff:fee7:25c1/64 
veth0.20@veth0   UP             10.20.20.1/24 fe80::7479:20ff:fee7:25c1/64 
    vlan protocol 802.1Q id 10 <REORDER_HDR> addrgenmode eui64 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 
Error: 8021q: Invalid VLAN id.
```

What differs on your machine is the interface numbers and the MAC addresses  
What must not differ is the 802.1Q tag being present, the number, and the error on 4095  

If you did these steps on a real switch  
you would also need to make the port a trunk and set the native VLAN  
and the chapter after this one opens that part  

</details>
