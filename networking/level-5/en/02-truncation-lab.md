# Chapter 2 lab: the reply that does not fit

Chapter: [02-truncation.md](02-truncation.md)  

The lab for chapter 2 alone  
Expected time is fifteen minutes  

## What you will do

Ask for an answer with a small buffer and read the flags that say whether the reply was cut  
And see what happens when the resolver on your machine does not honour the size you asked for  

## What you need

Linux with `dig`  
Nothing that needs root  

## Steps

1 Ask with a small buffer

```
dig +bufsize=512 +ignore example.com | grep -E 'flags:' | head -1
```

2 Ask again and read the EDNS line

```
dig +bufsize=512 example.com | grep -E 'EDNS' | head -1
```

## What success looks like

Step 1 prints the flags line, and if the reply was truncated it contains `tc`  
Step 2 prints the EDNS line and the buffer size that was actually used  

On the machine I ran this on neither line showed `tc`, and the EDNS line said `udp: 1232`, which means the resolver on this machine used its own size and ignored the five hundred and twelve I asked for  
That is a finding rather than a failure: the truncation flag is set by the server that had to cut the reply, and a resolver that answers from its cache never cuts anything  
To see the flag for real you need a server you control that returns a large answer over UDP, which the chapter describes and this machine cannot host without root  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: needs-network -->

```
dig +bufsize=512 +ignore example.com | grep -E 'flags:' | head -1
dig +bufsize=512 example.com | grep -E 'EDNS' | head -1
```

Real output from the machine I ran it on

```
;; flags: qr rd ra; QUERY: 1, ANSWER: 2, AUTHORITY: 0, ADDITIONAL: 1
; EDNS: version: 0, flags:; udp: 1232
```

What it proves: the size of the reply is negotiated, the flag that says it was cut is the server's statement, and the number that decides is the one the two ends agreed rather than the one you typed  
What differs on your machine: whether your resolver honours the size you ask for  

</details>
