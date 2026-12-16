# 6 A service inside the house showing up on the internet, and how

Chapter lab: [06-port-forwarding-lab.md](06-port-forwarding-lab.md)  

## The situation

A service runs on an internal machine and people outside reach it  
And the question is who performs the translation and where that is read  

## The command and its output

```
cat /proc/sys/net/ipv4/ip_forward; ls -l /proc/net/nf_conntrack 2>&1
```

Real output  

```
0
-r--r----- 1 root root 0 Dec 15 15:49 /proc/net/nf_conntrack
```

## What it proves and what it does not

What it proves  
Forwarding packets between interfaces is off on this machine  
And the connection tracking table exists, readable by root only  

What it does not prove  
It does not prove no translation happens elsewhere  
The translation may live on the router or on an intermediary outside this machine  

And the difference between forwarding and translation  
Forwarding lets the machine carry packets that are not its own  
Translation rewrites the source or destination address inside the packet  

## What breaks it

Reading state from one machine is not enough  
If the translation lives on the router  
the internal machine keeps reporting `ip_forward = 0` while the service stays exposed  

And the case where the command lies  
If translation happens on this machine through nftables  
those files will not show the rules  
And you need that tool's own command  

## Exercise

Read the forwarding state and try to read the tracking table  
And say what you could prove and what needs rights  

<details>
<summary>Answer</summary>

```
cat /proc/sys/net/ipv4/ip_forward
head -1 /proc/net/nf_conntrack 2>&1
```

Real output  

```
0
head: cannot open '/proc/net/nf_conntrack' for reading: Permission denied
```

Forwarding is off  
And the tracking table is readable by root only  

What you could prove is that this machine does not forward packets  
What needs rights is reading the connections passing through it  
And to see the real translation you need the configuration on the machine performing it  

</details>
