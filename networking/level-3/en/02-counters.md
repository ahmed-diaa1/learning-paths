# 2 The counters that climb on their own

Chapter lab: [02-counters-lab.md](02-counters-lab.md)  

Every network interface has counters, and the system increases them by itself with every packet. You can read them at any moment.  

Those counters are the fastest way to know whether packets are being lost on the wire, without any packet analyser.  

## The counters that matter

| Counter | Meaning |
|---|---|
| `RX bytes` | bytes received |
| `TX bytes` | bytes sent |
| `errors` | packets with an error at the link level |
| `dropped` | packets dropped while the interface was busy |

And inside every connection there is a counter called `retrans`, the number of times the kernel sent the same data again because the acknowledgement did not arrive.  

## The lab

### Step 1: read the interface counters

```
ip -s link show eth0 | head -8
```

`-s` adds the statistics.  

Real output:  

```
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc pfifo_fast state UP mode DEFAULT group default qlen 1000
    link/ether 6a:b8:9a:3f:81:e5 brd ff:ff:ff:ff:ff:ff
    RX:  bytes packets errors dropped  missed   mcast           
        163722     707      0       0       0       0 
    TX:  bytes packets errors dropped carrier collsns           
        110502     297      0       0       0       0 
```

The last two lines are the ones you care about, and all of them are zero here.  

What this proves: the interface is running with no errors and no drops, and a `dropped` count climbing over time means the interface cannot keep up with the traffic.  

What will differ on your machine: the numbers and the interface names.  

### Step 2: read the counters of one connection

```
curl -s -o /dev/null https://example.com
ss -tin | grep -A1 ESTAB | head -4
```

`-i` shows the connection's internal information.  

Real output:  

```
ESTAB      0      0      [::ffff:172.20.189.127]:8080  [::ffff:172.20.0.1]:52510
	 cubic wscale:14,7 rto:212 rtt:8.391/13.925 ato:40 mss:1448 pmtu:1500 cwnd:10 bytes_sent:12918 bytes_acked:12918 bytes_received:13182 segs_out:31 segs_in:28 data_segs_out:18 data_segs_in:16
```

The second line holds every number for that connection, and `bytes_sent` equals `bytes_acked` here, meaning everything sent was confirmed received.  

What this proves: `bytes_sent` much larger than `bytes_acked` means data is still on the way, and a connection carrying a large `retrans` means loss on the wire.  

### Step 3: take two readings and compare

```
ip -s link show eth0 | grep -A1 RX
sleep 5
ip -s link show eth0 | grep -A1 RX
```

The numbers climb, and what matters is the difference between the two readings, not the number itself.  

What this proves: the counters are cumulative since the interface came up, and the rate per second is what tells you something in diagnosis.  

## Wrong ideas

A zero error count means the wire is fine. These counters are at the interface level, and loss after your interface, in the routers, is not counted on your machine.  

Losing packets means the machine has a problem. Loss can happen anywhere on the path, and `retrans` tells you loss happened without telling you where.  

## What will differ on your machine

The numbers. What stays is reading the difference rather than the value.  

## Something that makes a difference

Before you open a packet analyser, take two readings of the counters with a gap between them. A difference carrying errors or drops means the problem is at your end, and a clean difference means the problem is on the path, not on your machine.  
