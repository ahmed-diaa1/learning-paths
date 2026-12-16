# 6 A name that returns two addresses and a browser that picks one

Chapter lab: [06-dns-lab.md](06-dns-lab.md)  

## The situation

A site works for some people and fails for others  
And whoever says the problem is the server is wrong  
The name returns more than one address and the client picks one of them  

## The command and its output

```
dig example.com A +noall +answer +stats | head -4
```

Real output  

```
example.com.		164	IN	A	104.20.23.154
example.com.		164	IN	A	172.66.147.243
;; Query time: 0 msec
;; SERVER: 172.21.0.1#53(172.21.0.1) (UDP)
```

## What it proves and what it does not

What it proves  
The name returns two addresses  
The TTL is 164 seconds  
And the server that answered is the local resolver, not the server that owns the name  

What it does not prove  
It does not prove either address works  
It does not prove everyone sees the same addresses  
It does not prove the order is stable  

The order changes  
And `dig +short` returns them in a different order from the full reply in many cases  

## What breaks it

That 164 is not the original value  
It is what remains of the count  
Ask again and the number is smaller  
And whoever builds on a fixed TTL is wrong  

And the case where the command lies  
If the resolver answers from cache you can see an old address for a while  
And the server may have changed its address an hour ago  

## Exercise

Ask for the same name twice in a row  
Compare the order and the TTL  
And say whether that result is enough to judge the server as working  

<details>
<summary>Answer</summary>

```
dig +short example.com A; dig +short example.com A; dig example.com A | grep -E 'ANSWER:|Query time'
```

Real output  

```
172.66.147.243
104.20.23.154
104.20.23.154
172.66.147.243
;; ANSWER: 2
;; Query time: 0 msec
```

The order changed between the two queries  
The count stayed at two  
And `Query time` is zero because the reply came from cache  

That result is not enough to judge the server as working  
It says the name resolves to two addresses, not that connecting to them succeeds  
A verdict needs a real connection to each one  

</details>
