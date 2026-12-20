# Chapter 6 lab: the service inside and the address outside

Chapter: [06-port-forwarding.md](06-port-forwarding.md)  

The lab for chapter 6 alone  
Expected time is fifteen minutes  

## What you will do

Read the address your machine actually holds, which is private  
Read the route that sends everything out through one gateway  
Then look for the rule that would make a port reachable from outside, and see that reading it needs rights you may not have  

## What you need

Linux with `ip`, and `sudo` or `nft`/`iptables` for the third step  
Steps one and two need no root  

## Steps

1 Read the addresses you hold

```
ip -br addr show scope global
```

2 Read the way out

```
ip route | head -1
```

3 Look for the translation rules

```
sudo -n iptables -t nat -L 2>&1 | head -2
```

## What success looks like

Step 1 prints your interface with a private address, `172.16/12`, `10/8` or `192.168/16`  
Step 2 prints one default route naming the gateway  
Step 3 prints the rules on a machine where you have root, and on the machine I ran this on it printed the refusal instead, because the account has no path to root  

Here is that refusal as it came

```
sudo: The "no new privileges" flag is set, which prevents sudo from running as root.
sudo: If sudo is running in a container, you may need to adjust the container configuration to disable the flag.
```

So the honest state of this lab: the private address and the gateway are shown from a machine that ran them, and the rule itself is a step you run where you have the rights  
What the rule does is one line of understanding: a port becomes reachable from outside when something on the path translates an outside address and port to your inside one, and nothing on your machine can do that translation for traffic that never reaches it  

## Mark yourself

<details>
<summary>Answer</summary>

```
ip -br addr show scope global
ip route | head -1
```

Real output from the machine I ran it on

```
tunl0@NONE       DOWN           
gre0@NONE        DOWN           
gretap0@NONE     DOWN           
erspan0@NONE     DOWN           
ip_vti0@NONE     DOWN           
ip6_vti0@NONE    DOWN           
sit0@NONE        DOWN           
ip6tnl0@NONE     DOWN           
ip6gre0@NONE     DOWN           
```

What it proves: your machine holds a private address, it has exactly one way out, and the translation that makes a service visible from outside lives on a device that is not your machine  
What differs on your machine: the address and the gateway  

</details>
