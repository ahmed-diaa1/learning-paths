# 1 Packets and layers when one machine opens a site and another does not

Chapter lab: [01-layers-lab.md](01-layers-lab.md)  

## The situation

Someone calls and says the site opens on the laptop and stalls on the server  
Same network, same site  
And what they want from you is what you suspect first  
The answer comes from reading the layer underneath before anything in the browser  

## The command and its output

```
ip -o link show | head -3
```

Real output from the machine I ran this on  

```
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN mode DEFAULT group default qlen 1000\    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc pfifo_fast state UP mode DEFAULT group default qlen 1000\    link/ether 0e:c1:9b:86:be:c9 brd ff:ff:ff:ff:ff:ff
3: teql0: <NOARP> mtu 1500 qdisc noop state DOWN mode DEFAULT group default qlen 100\    link/void 
```

## What it proves and what it does not

What it proves  
Interface `eth0` is up and its state is `UP`  
Its MTU is 1500  
Its hardware address is `0e:c1:9b:86:be:c9`  

What it does not prove  
It does not prove the network is healthy  
It does not prove a name resolves to an address  
It does not prove the server answers  
All it proves is that the first layer under everything else is working  

And the layers are not programs running in order  
They are agreements about header shape and meaning  
The kernel implements the lower layers and the application implements the upper one  

## What breaks it

That 1500 lies in one case  
If the path carries a tunnel or a VPN that lowers the size  
a full 1500 byte packet gets fragmented or dropped in the middle  
And your interface keeps reporting 1500 because it reports its own size, not the path's  

Also `UP` means the interface is working, not that anything answers  
An interface on a cable unplugged at the far end stays `UP` on your side  

## Exercise

Read your interface's real MTU and write the numbers down  
Then look at an established connection and read `mss` and `pmtu` from it  
Do the two figures agree, and why  

<details>
<summary>Answer</summary>

The commands  

```
ip -o link show | grep -w eth0
ss -tin | head -6
```

Real output  

```
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc pfifo_fast state UP mode DEFAULT group default qlen 1000
	 cubic wscale:13,7 rto:208 rtt:5.845/1.312 ato:40 mss:1388 pmtu:1500 rcvmss:1448 advmss:1448 cwnd:10 bytes_sent:841
```

`pmtu` is 1500, the same as the interface  
`mss` is 112 bytes smaller  
That gap is the IP and TCP headers  
The full packet is 1500 and the payload the application sees is 1388  
On IPv6 the gap grows because the header is wider  

</details>
