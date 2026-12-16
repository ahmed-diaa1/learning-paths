# 2 Before anything else, know what shape this machine is

Chapter lab: [02-recon-lab.md](02-recon-lab.md)  

## The situation

You are asked for a report on a machine before it enters a review  
And the question is what goes in that report without touching anything  

## The command and its output

```
ip -br addr | grep -v DOWN | head -2
```

Real output  

```
lo               UNKNOWN        127.0.0.1/8 ::1/128 
eth0             UP             172.20.6.228/16 
```

## What it proves and what it does not

What it proves  
Two interfaces are active  
The outside one sits on `172.20.0.0/16`  
And the address is from the private range  

What it does not prove  
It does not prove the machine is off the internet  
A private range is translated to a public one at the gateway  
And it does not prove there are no other interfaces further down  

What goes in the report is the address, the network and the gateway  
And the note that the address is private, not public  

## What breaks it

This shows current addresses only  
If the machine takes its address from a service  
the address can change after a reboot  
And a report built on that address goes stale quickly  

And the second case  
If the machine holds many interfaces most of them down  
`grep -v DOWN` hides them and you may think the machine is simple when it is not  

## Exercise

Show every interface, not only the active ones  
Compare the count with what you saw  
And say why the difference matters in a report  

<details>
<summary>Answer</summary>

```
ip -br addr | wc -l; ip -br addr | grep -c UP
```

Real output  

```
12
1
```

Twelve interfaces in the list and one in state `UP`  

The difference matters because the down interfaces appear in the full list  
And whoever reads a report showing two interfaces will not see the ten others ready to be brought up  
And whoever brings one up changes the machine's surface without anyone noticing  

</details>
