# Level two lab: thirty seconds before the page opens

## The ticket

A client says the site takes thirty seconds before it starts loading  
Then it opens normally  
Everyone else at the same company sees no problem  
And a likely cause plus one step to confirm it is what is wanted  

## Step 1: What the name returns

```
dig +short AAAA example.com | head -3; dig +short A example.com | head -3
```

Real output  

```
2606:4700:10::ac42:93f3
2606:4700:10::6814:179a
172.66.147.243
104.20.23.154
```

## Step 2: Does the machine have an IPv6 route

```
ip -6 route; cat /proc/sys/net/ipv6/conf/all/disable_ipv6
```

Real output  

```
1
```

No IPv6 route, and IPv6 is disabled on this machine  

## Step 3: A closed port and a silent one

```
TIMEFORMAT='refused=%3R'; time (exec 3<>/dev/tcp/127.0.0.1/9999)
TIMEFORMAT='silent=%3R'; time (timeout 3 bash -c "exec 3<>/dev/tcp/192.0.2.1/80")
```

Real output  

```
bash: connect: Connection refused
refused=0.000
silent=3.001
```

## Step 4: The connection counters

```
ss -tin | head -4 | tail -2
```

Real output  

```
	 cubic wscale:14,7 rto:208 rtt:5.648/10.49 ato:40 mss:1448 pmtu:1500 rcvmss:1448 advmss:1448 cwnd:10 bytes_sent:61478 bytes_acked:61478
```

## The analysis

The name returns two IPv6 addresses and two IPv4 ones  
The machine has IPv6 disabled so it never tries them  
A refusal is instant while silence lasts to the timeout  
And `rtt` is small with the connection established  

The likely cause for the ticket  
If the client's machine has IPv6 enabled with no working route  
the attempt sits waiting until it fails and then falls back to IPv4  
And that wait lands close to the thirty seconds they complain about  

And the step that confirms it  
Measure from the client's own machine with `curl -6` alone and `curl -4` alone  
If `-6` sits waiting while `-4` returns fast, the cause is confirmed  

## Lab exercise

Run the four steps on your machine  
Write a three line answer with the likely cause, the evidence, and the next step  

<details>
<summary>Answer</summary>

The answer looks like  

The name returns IPv6 addresses, which is what makes the client try them first  
My machine has IPv6 disabled so it never tries, and the measurement here does not suffer the problem  
The next step is a measurement from the client's machine on IPv6 alone  

And the evidence that separates the two causes  
An instant refusal means the service is not listening  
A long silence means the path is blocked or the address is not there  

</details>
