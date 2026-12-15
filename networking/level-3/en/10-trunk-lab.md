# Chapter 10 lab: two tags on one link

Chapter: [10-trunk.md](10-trunk.md)  

This is the lab for chapter ten alone  
Expected time is ten minutes  

## What you will build

One link between two ends  
Carrying VLAN 10 and VLAN 20  
With the tag visible on both ends  

## Steps

1 Prepare the two ends  

```
unshare -Urn sh
ip link add veth0 type veth peer name veth1
ip link set veth0 up; ip link set veth1 up
```

2 Create both tags on both ends  

```
for i in 10 20; do
  ip link add link veth0 name veth0.$i type vlan id $i
  ip link add link veth1 name veth1.$i type vlan id $i
  ip link set veth0.$i up; ip link set veth1.$i up
done
```

3 Read the tag on both ends  

```
ip -d link show veth0.10 | tail -1
ip -d link show veth1.10 | tail -1
```

4 Put a different number on one end  

```
ip link add link veth1 name veth1.30 type vlan id 30
ip link set veth1.30 up
ip addr add 10.10.10.3/24 dev veth1.30
```

5 Read the table  

```
ip route show | grep 10.10
```

## What success looks like

The two tags on the two ends carry the same number  
And the table after step four holds three routes to the same network  
One of them on a different tag  

If you find one route only  
then step four did not run on your machine  

## Mark yourself

<details>
<summary>Answer</summary>

```
ip -d link show veth0.10 | tail -1
ip -d link show veth1.10 | tail -1
ip -d link show veth1.30 | tail -1
```

Expected output looks like this  

```
    vlan protocol 802.1Q id 10 <REORDER_HDR> addrgenmode eui64 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 
    vlan protocol 802.1Q id 10 <REORDER_HDR> addrgenmode eui64 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 
    vlan protocol 802.1Q id 30 <REORDER_HDR> addrgenmode eui64 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 
```

What must agree is the number in the first two lines  
What must differ is the third  

If you work on two real switches  
the next step is `switchport mode trunk` on the port  
and setting the native VLAN on both ends  

</details>
