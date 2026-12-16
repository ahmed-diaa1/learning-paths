# 1 Someone says we have a security problem, and where you start

Chapter lab: [01-mindset-lab.md](01-mindset-lab.md)  

## The situation

A manager tells you something is wrong with the server  
And cannot say what  
What usually happens is people start from the last thing they heard  
And the right start decides whether you arrive or spend hours circling  

## The command and its output

```
ss -tuln; find / -xdev -perm -4000 -type f 2>/dev/null | wc -l
```

Real output  

```
Netid State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
tcp   LISTEN 0      4096               *:8080            *:*          
17
```

## What it proves and what it does not

What it proves  
One service listens on the machine  
And seventeen executables carry the high privilege bit  

What it does not prove  
It does not prove a breach  
It does not prove the machine is clean  
This is a picture of the machine's surface at this instant  

And the difference between a review and an investigation  
A review reads state and compares it with what should be  
An investigation starts from a specific event and hunts its traces  

## What breaks it

This list lies in one important case  
If a service opens its port a while after it starts  
this snapshot looks clean and the port appears afterwards  

And the second case  
The set of high privilege files changes with every package installed  
So the number 17 is not fixed and is no measure by itself  

## Exercise

Count the listening services on your machine  
Then count the high privilege files not owned by root  
And say which of the two figures deserves a question  

<details>
<summary>Answer</summary>

```
ss -tuln | tail -n +2 | wc -l
find / -xdev -perm -4000 ! -user root -type f 2>/dev/null | wc -l
```

Real output  

```
1
0
```

One listening service  
And zero high privilege files not owned by root  

The second figure is the one that deserves a question if it were not zero  
Because a file with the high bit whose owner is not root means someone else controls code that runs with high privilege  

</details>
