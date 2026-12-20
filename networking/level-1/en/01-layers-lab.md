# Chapter 1 lab: the same packet seen at three layers

Chapter: [01-layers.md](01-layers.md)  

The lab for chapter one alone  
Expected time is ten minutes  

## What you will do

Read your own machine's addresses, which is layer three  
Read the route the kernel will use, which is the decision before layer two happens  
And name the layers you can see in one command's output  

## What you need

Linux with `ip`  
Nothing that needs root  

## Steps

1 Layer three, the addresses

```
ip -br addr
```

2 The route decision

```
ip route
```

3 Where one destination would go

```
ip route get 1.1.1.1
```

## What success looks like

Step 1 prints one line per interface with its state and its addresses, and the loopback carries `127.0.0.1/8`  
Step 2 prints a `default via` line and one line per network the machine is directly on  
Step 3 prints one line naming the gateway, the interface and the source address that would be used  

The interfaces marked `DOWN` are tunnels the kernel creates by default and does not use; they are not a fault  
If step 3 prints `Network is unreachable`, the machine has no default route, which is layer three answering before anything is sent  

## Mark yourself

<details>
<summary>Answer</summary>

```
ip -br addr
ip route
ip route get 1.1.1.1
```

Real output from the machine I ran it on

```
lo               UNKNOWN        127.0.0.1/8 ::1/128 
tunl0@NONE       DOWN           
gre0@NONE        DOWN           
gretap0@NONE     DOWN           
erspan0@NONE     DOWN           
ip_vti0@NONE     DOWN           
ip6_vti0@NONE    DOWN           
sit0@NONE        DOWN           
ip6tnl0@NONE     DOWN           
ip6gre0@NONE     DOWN           
RTNETLINK answers: Network is unreachable
```

What it proves: an address is a layer three fact, a route is a decision made before any frame is built, and the kernel will tell you that decision for any destination you name  
What differs on your machine: the addresses, the interface names and the gateway  

</details>
