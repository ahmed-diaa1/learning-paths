# 7 A closed port and a dropped port, and the time tells them apart

Chapter lab: [07-filtering-lab.md](07-filtering-lab.md)  

## The situation

Someone says the service is not open  
And the question is whether the door is closed or something blocks the path  
From outside the two look nearly the same  

## The command and its output

```
TIMEFORMAT='refused=%3R'; time (exec 3<>/dev/tcp/127.0.0.1/9999)
```

Real output  

```
bash: connect: Connection refused
refused=0.000
```

## What it proves and what it does not

What it proves  
The refusal came instantly  
And that refusal means the machine answered by itself  

What it does not prove  
It does not prove a firewall exists  
A refusal means nothing is listening on that port  

And the second case  

```
TIMEFORMAT='silent=%3R'; time (timeout 3 bash -c "exec 3<>/dev/tcp/192.0.2.1/80")
```

Real output  

```
silent=3.001
```

Three seconds with no message at all  

What this proves  
Silence is not refusal  
Silence means packets leave and nothing answers, or something drops them on the way  

## What breaks it

Time is the difference  
A refusal is instant because the machine answers with a refusal packet  
Silence lasts until the timeout runs out  

And the case where the command lies  
If a machine in the middle answers in place of the destination  
you see a refusal that did not come from the machine you aimed at  

## Exercise

Try a closed port on your machine and a port on an address that is not there  
Compare the time and the message  
And say what separates the two cases  

<details>
<summary>Answer</summary>

```
TIMEFORMAT='refused=%3R'; time (exec 3<>/dev/tcp/127.0.0.1/9999) 2>&1 | tail -2
TIMEFORMAT='silent=%3R'; time (timeout 3 bash -c "exec 3<>/dev/tcp/192.0.2.1/80")
```

Real output  

```
bash: connect: Connection refused
refused=0.000
silent=3.001
```

The refusal is instant and carries a message  
Silence lasts three seconds with no message  

That difference separates a service that is not running from a path that is blocked  
And whoever reads silence as the service being down builds on nothing  

</details>
