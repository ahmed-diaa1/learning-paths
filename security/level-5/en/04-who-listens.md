# 4 Who listens on the network

Chapter lab: [04-who-listens-lab.md](04-who-listens-lab.md)  

A machine running a service opens a port  
And that port is a door that opens when someone knocks  

The list telling you which doors are open, and who opened them  
is the first thing read in any review  

## The exercise

### Step 1: Show what is listening

```
ss -tuln
```

`-t` for TCP  
`-u` for UDP  
`-l` for listening only  
`-n` keeps numbers as numbers instead of names  

Real output  

```
Netid State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
tcp   LISTEN 0      4096               *:8080            *:*          
```

One line  
Port 8080 on TCP  
And the star means it listens on every address, not one  

What this proves  
This machine has exactly one listening service  
And the star is a decision with consequences, because it widens reach  

### Step 2: Count the listeners

```
ss -tuln | tail -n +2 | wc -l
```

Real output  

```
1
```

One line beyond the header  

What this proves  
Counting is a review tool  
The difference between one and twenty is the difference between a quiet machine and an open one  

### Step 3: Find out who opened the port

```
ss -tulnp
```

`-p` asks for the process name  

Real output  

```
tcp   LISTEN 0      4096               *:8080            *:*    users:(("agent-exec-serv",pid=814,fd=3))
```

The port belongs to a process named `agent-exec-serv`, number 814  

What this proves  
The line ties the network to the process  
Without that tie you cannot close anything because you do not know whose it is  

### Step 4: See the connection summary

```
ss -s
```

Real output  

```
Total: 13
TCP:   2 (estab 1, closed 0, orphaned 0, timewait 0)

Transport Total     IP        IPv6
RAW	  0         0         0        
UDP	  0         0         0        
TCP	  2         0         2        
INET	  2         0         2        
```

One established connection  
No UDP at all  
And nothing waiting  

What this proves  
The summary shows the overall state quickly  
And a machine with no UDP listening is a machine built for a narrow purpose  

### Step 5: Try to talk to the port

```
timeout 3 bash -c "exec 3<>/dev/tcp/127.0.0.1/8080 && head -c 100 <&3"
```

Real output  

```
```

No output at all  
And the command ran until the time ran out  

What this proves  
The door is open but whatever is behind it does not answer words  
And a check has to tell an open port apart from a port that responds  

### Step 6: Read the star correctly

A star in the address means the port listens on every address the machine holds  
Had it said `127.0.0.1` it would listen on the machine itself only  
Had it said an external address it would listen on that interface only  

What this proves  
The bind address is not a detail  
It is the difference between a local service and one open to the network  

### Step 7: Tie this to the decision

Every listening port is attack surface  
And whoever opens a port must know who is supposed to reach it  

What this proves  
A review starts from this list  
And the decision is not to close everything, it is to know everything open and why  

## What changes on your machine

Your listener count will be far larger on a machine with a desktop  
`ss -p` may need administrative rights to show another user's processes  
And your addresses will be more specific than a star  

To see ports from outside this machine you need a scanner on another machine  
`nmap` is not installed here, so this chapter contains no measurement from outside  
