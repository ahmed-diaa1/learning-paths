# 8 One case and every tool on the same question

Chapter lab: [08-advanced-triage-lab.md](08-advanced-triage-lab.md)  

## The situation

A vague complaint that the connection to the service is slow  
And the question is where to start so you do not sweep everything  

## The command and its output

```
ss -tin | head -4
```

Real output  

```
State Recv-Q Send-Q         Local Address:Port        Peer Address:Port Process
ESTAB 0      0      [::ffff:172.20.6.228]:8080 [::ffff:172.20.0.1]:45298
	 cubic wscale:14,7 rto:208 rtt:5.648/10.49 ato:40 mss:1448 pmtu:1500 rcvmss:1448 advmss:1448 cwnd:10 bytes_sent:61478 bytes_acked:61478
```

## What it proves and what it does not

What it proves  
The connection is established  
`rtt` is about 5 milliseconds  
`mss` is 1448 and `pmtu` 1500  
And there are packets in flight, since `cwnd` is 10  

What it does not prove  
It does not prove the service itself is fast  
These counters describe transport, not the application  

And the order that goes in the report  
The connection and its timing from the layer below  
Then the service's state  
Then the application  

## What breaks it

`ss -tin` shows the instant  
And a slow connection may be sitting on a different connection than this one  

And the case where the command lies  
If the problem is in the application itself  
every counter here looks healthy while the service stays slow  

## Exercise

Take three measurements of the service  
Timing from `ss`, the port's state, and a real reply from `curl`  
And say which one points at where the problem sits  

<details>
<summary>Answer</summary>

```
ss -tin | head -4 | tail -2
ss -tuln
curl -s -o /dev/null -w 'code=%{http_code} total=%{time_total}\n' http://127.0.0.1:8080
```

Real output  

```
	 cubic wscale:14,7 rto:208 rtt:5.648/10.49 ato:40 mss:1448 pmtu:1500 rcvmss:1448 advmss:1448 cwnd:10
tcp   LISTEN 0      4096               *:8080            *:*          
code=404 total=0.000301
```

`rtt` is small, the port listens and the reply came back in 0.3 milliseconds  
So transport and the service are fast, and the 404 means the path is missing rather than the service being slow  

So if a problem exists it sits in the application or in the requested path  
Not in the network and not in the listening socket  

</details>
