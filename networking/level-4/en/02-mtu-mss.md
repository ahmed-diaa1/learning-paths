# 2 The largest size: why one connection hangs on some sites

Chapter lab: [02-mtu-mss-lab.md](02-mtu-mss-lab.md)  

Every interface has a maximum packet size called **MTU**, and every connection agrees a maximum data size called **MSS**.  

The difference is simple: MTU measures the whole packet including headers, and MSS measures the data alone.  

## The numbers

| Number | Meaning |
|---|---|
| 1500 | the common MTU on ethernet |
| 1448 | the MSS you saw on a live connection |
| 40 | IPv6 headers plus TCP |

The arithmetic: 1500 minus 40 is 1460, and the 1448 you saw is 12 bytes under that because the header carries options.  

## The lab

### Step 1: read the MTU

```
ip link show eth0 | head -1
```

Real output:  

```
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc pfifo_fast state UP mode DEFAULT group default qlen 1000
```

What this proves: the largest size on this interface is 1500 bytes, and any packet bigger than that gets split or dropped.  

### Step 2: read the MSS from a live connection

```
ss -tin | grep -o 'mss:[0-9]*' | head -3
```

Real output:  

```
mss:1448
mss:1448
mss:1448
```

What this proves: the connections all agreed the same size, and it sits under the MTU by the headers.  

### Step 3: understand when this becomes a problem

If the path carries a link with a smaller maximum than 1500, large packets get dropped or split, and the symptoms are strange: a connection opens and a page stops halfway, or some sites work and others do not.  

What this proves: a size problem does not show as a clear error, it shows as a hang, which is why people look in the wrong place.  

### Step 4: know the fix is not always to lower the size

There is a mechanism called **path MTU discovery** that lets both sides learn the right size, and it relies on ICMP messages. Block those messages in a firewall and the mechanism fails and the page hangs.  

What this proves: a firewall blocking ICMP can break healthy connections, and that is one of the most common reasons a site works in one place and fails in another.  

## Wrong ideas

MTU is a fixed number everywhere. 1500 is common, and a path can carry a smaller link.  

A hanging page means a slow server. It can mean a large packet that cannot get through, and the difference is that the first finishes on its own and the second stays hanging.  

## What will differ on your machine

The MTU and the MSS. What stays is the arithmetic and the gap between the two numbers.  

## Something that makes a difference

When a site hangs in one place and opens in another, check the MTU on the interface, and if there is a tunnel or a VPN, note that the tunnel lowers the size, which explains the case.  
