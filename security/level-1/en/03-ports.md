# 3 An open port and nobody knows who opened it

Chapter lab: [03-ports-lab.md](03-ports-lab.md)  

## The situation

A review turns up an open port on a machine  
And the question is who opened it and whether it should be open  

## The command and its output

```
ss -tulnp | tail -1
```

Real output  

```
tcp   LISTEN 0      4096               *:8080            *:*    users:(("agent-exec-serv",pid=814,fd=3))
```

## What it proves and what it does not

What it proves  
Port 8080 listens on every address  
The process that opened it is named `agent-exec-serv`, number 814  
And it holds file descriptor 3  

What it does not prove  
It does not prove the service is harmful  
And it does not prove the firewall allows reach from outside  

And the star means  
The port listens on every address the machine holds  
Had it been on `127.0.0.1` it would be local only  

## What breaks it

`ss -p` needs rights to show other users' processes  
So without root you may see the port without a process name  
And whoever concludes no name means no process is wrong  

And the second case  
A port can listen with nothing behind it answering  
A service opens its port before it is ready  

## Exercise

Show the listeners with their process names  
And compare a port listening on every address with one listening locally only  

<details>
<summary>Answer</summary>

```
ss -tuln; ss -tulnp 2>&1 | tail -1
```

Real output  

```
Netid State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
tcp   LISTEN 0      4096               *:8080            *:*          
tcp   LISTEN 0      4096               *:8080            *:*    users:(("agent-exec-serv",pid=814,fd=3))
```

The first shows the address without the process  
The second ties the two together  

And the difference between `*:8080` and `127.0.0.1:8080` is the difference between a service open to the network and one that stays local  
And whoever binds on the star widens the attack surface without meaning to  

</details>
