# 2 A name answered from the root while nobody saw the walk

Chapter lab: [02-dns-deep-lab.md](02-dns-deep-lab.md)  

## The situation

A question repeats: where does a name get resolved  
The resolver reports zero milliseconds  
And the question is whether that means no journey happened at all  

## The command and its output

```
dig +short . NS | head -3; dig +trace example.com A 2>&1 | grep -c "Received"
```

Real output  

```
k.root-servers.net.
e.root-servers.net.
a.root-servers.net.
4
```

## What it proves and what it does not

What it proves  
Thirteen root servers exist and three of them appeared  
And walking from the root to this name took four hops  

What it does not prove  
It does not prove your resolver walks that path every time  
It walks once and keeps the result  

And the difference between `+trace` and an ordinary query  
`+trace` walks the path itself from the root  
An ordinary query takes the answer from cache  

## What breaks it

The number four is not fixed  
A name with more subdomains needs more hops  
And a signed zone adds queries for keys  

And the case where the command lies  
If your resolver forwards to another server  
`+trace` walks from your machine, not from that one  
So the path you see is not the one ordinary use takes  

## Exercise

Count all the root servers  
Measure the hops for an ordinary name  
And say whether the two figures are related  

<details>
<summary>Answer</summary>

```
dig +short . NS | wc -l; dig +trace example.com A 2>&1 | grep -c "Received"
```

Real output  

```
13
4
```

Thirteen root servers  
And four hops for the name  

The two are unrelated  
All the roots answer the same thing  
A query goes to one of them  
And hops are counted by the levels of the name, not by the number of servers  

</details>
