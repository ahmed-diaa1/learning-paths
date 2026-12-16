# 5 Finding out whether a port is open, without a scanner

Chapter lab: [05-port-check-without-a-scanner-lab.md](05-port-check-without-a-scanner-lab.md)  

A scanner is not magic  
It opens a connection to the port and reads the answer  

You can do the same from a shell  
Without installing anything  

This chapter makes that connection and shows the difference between refused, open and silent  

## The exercise

### Step 1: Try some ports on your own machine

```
for p in 22 80 443 8080 9999; do (exec 3<>/dev/tcp/127.0.0.1/$p) 2>/dev/null && echo "$p open" || echo "$p closed"; done
```

`/dev/tcp` is a `bash` feature that opens a TCP connection when you write the address and port  
And the loop tries five ports  

Real output  

```
22 closed
80 closed
443 closed
8080 open
9999 closed
```

One port open, 8080  
The rest closed  

What this proves  
Open and refused both come back as a shell status  
And what decides is whoever answers the connection  

### Step 2: Tie the result to what you saw earlier

Port 8080 is the same one that appeared in the listener list  
Belonging to a process running on the machine  

What this proves  
The local list and the connection from outside agree  
If they disagreed something in between would be blocking  

### Step 3: Understand the three states

An open port answers with acceptance  
A closed port answers with an immediate refusal  
A port behind a firewall says nothing at all  

And silence is the state that wastes time in a scan  

What this proves  
A refusal is information  
Silence is not  
And whoever reads a scan result has to tell them apart  

### Step 4: See what I could not do

A real scan sends to hundreds of ports in parallel and measures timing  
The recognised tool is `nmap` and it is not installed here  
And this machine has no administrative rights to install it  

What this proves  
What this chapter holds is the idea  
And the chapter does not claim to be a full scan  

### Step 5: Read the ethical line

Scanning a machine that is not yours is not an exercise  
Even if it is one port  

What this proves  
The tool is not the problem  
The question is always who you point it at  

## What changes on your machine

Your open ports will differ  
`/dev/tcp` exists in `bash`, not in every shell  
And on a network with a firewall you will see silence instead of refusal in many cases  
