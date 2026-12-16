# 1 A slow connection whose cause is a window, not the wire

Chapter lab: [01-tcp-inside-lab.md](01-tcp-inside-lab.md)  

## The situation

A connection between your machine and a server moves data slowly  
And the first question is whether the problem is the network or TCP itself  
The difference is read from the connection's counters  

## The command and its output

```
ss -tin | head -4
```

Real output  

```
State Recv-Q Send-Q         Local Address:Port        Peer Address:Port Process
ESTAB 0      0      [::ffff:172.20.6.228]:8080 [::ffff:172.20.0.1]:45298
	 cubic wscale:14,7 rto:208 rtt:5.648/10.49 ato:40 mss:1448 pmtu:1500 rcvmss:1448 advmss:1448 cwnd:10 bytes_sent:61478 bytes_acked:61478 bytes_received:308102 segs_out:10032 segs_in:10023
```

## What it proves and what it does not

What it proves  
The connection is established on a local interface  
`mss` is 1448 and `pmtu` 1500  
`cwnd` is 10  
`rtt` is about 5 milliseconds  
And everything sent was acknowledged, because `bytes_sent` equals `bytes_acked`  

What it does not prove  
It does not prove the connection is fast  
A `cwnd` of 10 means ten packets in flight before waiting for an acknowledgement  
And on a long path that number decides speed, not the width of the wire  

## What breaks it

`cwnd` grows with time and shrinks with loss  
So loss on the network lowers `cwnd` and the speed with it  
And whoever reads a small number as a fixed setting is wrong  

And the case where the command lies  
`ss -tin` shows counters at this instant  
And a problem that happens once a minute may not appear in this snapshot  

## Exercise

Open a connection and read `cwnd` and `rtt`  
Then read the system's congestion control setting  
And say what governs speed here  

<details>
<summary>Answer</summary>

```
ss -tin | head -4; cat /proc/sys/net/ipv4/tcp_congestion_control
```

Real output  

```
	 cubic wscale:14,7 rto:208 rtt:5.648/10.49 ato:40 mss:1448 pmtu:1500 rcvmss:1448 advmss:1448 cwnd:10 bytes_sent:61478 bytes_acked:61478
cubic
```

The system uses `cubic`  
`cwnd` starts at ten packets  
And `rtt` is five milliseconds  

What governs speed is the window multiplied by the round trip time  
And the wire is not the problem while both figures stay reasonable  

</details>
