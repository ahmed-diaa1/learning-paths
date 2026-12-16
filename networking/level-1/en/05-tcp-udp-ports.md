# 5 A service running on a machine that nobody can reach

Chapter lab: [05-tcp-udp-ports-lab.md](05-tcp-udp-ports-lab.md)  

## The situation

Someone says the service is running and they can see it in the log  
And from your machine you cannot reach it  
The question is not the service  
The question is which address it listens on  

## The command and its output

```
ss -tuln
```

Real output  

```
Netid State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
tcp   LISTEN 0      4096               *:8080            *:*          
```

## What it proves and what it does not

What it proves  
One service listens on TCP  
The port is 8080  
And the star means it listens on every address  

What it does not prove  
It does not prove anyone reaches it from outside  
It does not prove the service answers words  
A port can be open with nothing behind it that talks  

And the states you see in `ss -tan` each mean something  

```
ss -tan | awk 'NR>1{print $1}' | sort | uniq -c
```

Real output  

```
      1 ESTAB
      1 FIN-WAIT-1
      1 LISTEN
      2 TIME-WAIT
```

`ESTAB` is an established connection  
`TIME-WAIT` is a connection closed by one side and waiting a while  
`FIN-WAIT-1` is one side closed and the other has not  
And `LISTEN` is waiting for a connection  

## What breaks it

The star in the address is what makes the difference  
Had the address been `127.0.0.1` the service would be local only and unreachable from the network  
And whoever sees `LISTEN` and reads it as external reachability loses time looking elsewhere  

And `TIME-WAIT` confuses many people  
It is not a fault  
It is the side that closed first waiting to be sure the last reply arrived  

## Exercise

List your listeners and read the bind address  
Then say whether someone on another network could reach it  

<details>
<summary>Answer</summary>

```
ss -tuln
```

Real output  

```
Netid State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
tcp   LISTEN 0      4096               *:8080            *:*          
```

The address `*` means every address on the machine  
So anyone on the network can reach 8080 if the firewall allows it  
Had it read `127.0.0.1:8080` only the machine itself could reach it  
And judging reach from outside also needs the firewall configuration read  

</details>
