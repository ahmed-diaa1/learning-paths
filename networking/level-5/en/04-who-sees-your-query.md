# 4 Who sees your query

Chapter lab: [04-who-sees-your-query-lab.md](04-who-sees-your-query-lab.md)  

A DNS query does not travel alone from your machine to the server that owns the name  
It passes at least one resolver  
And that resolver sees every name you ask for  

Sometimes the query carries part of your address  
So the server can answer with something near you  

This chapter shows you that part directly, then shows who actually validates the signature  

## The exercise

### Step 1: Send your address with the query

```
dig +subnet=203.0.113.0/24 @1.1.1.1 example.com A
```

`+subnet` adds an option carrying a network from your address  
The address `203.0.113.0` is from the documentation range, not a real one  

Real output, trimmed  

```
;; flags: qr rd ra ad; QUERY: 1, ANSWER: 2, AUTHORITY: 0, ADDITIONAL: 1

; EDNS: version: 0, flags:; udp: 1232
```

The reply came back without echoing the part I sent  
And the `ad` flag is present  

What this proves  
The server received the address but did not write it into the reply  
And `ad` means it validates signatures  

### Step 2: The same query against the local resolver

```
dig +subnet=203.0.113.0/24 example.com A
```

Real output, trimmed  

```
;; flags: qr rd ra; QUERY: 1; ANSWER: 2
```

No `ad` flag here  
With the same query  

What this proves  
Validation is not a property of DNS  
It is a property of the server that answered you  
And the two servers behaved differently on the same question  

### Step 3: Look at the signature on the root

```
dig +dnssec . DNSKEY | grep -c RRSIG
```

Real output  

```
1
```

The query for the root's keys came back with one signature attached  

What this proves  
The chain starts at the top  
The root key is the point everything else is verified against  

### Step 4: Read the key itself

```
dig +short . DNSKEY | head -3
```

Real output, trimmed  

```
256 3 8 AwEAAcorNxNc9t0ue1ZenPjVMRujlQ2YLBJ0pR/4XMjHby9vr03cRxFS ...
257 3 8 AwEAAaz/tAm8yTn4Mfeh5eyI96WSVexTBAvkMgJzkKTOiW1vkIbzxeF3 ...
257 3 8 AwEAAa96jeuknZlaeSrvyAJj6ZHv28hhOKkx3rLGXVaC6rXTsDc449/c ...
```

256 means an ordinary signing key  
257 means a key-signing key  
8 is the algorithm type  

What this proves  
The keys themselves have types  
And type 257 is what signs the other keys  

### Step 5: Tie this back to your own choice

The local resolver decides whether to validate  
And the public server you use decides whether to send you the validated flag  

What this proves  
Choosing a resolver is a security decision  
Not merely a speed setting  

### Step 6: What could not be measured

What happens on the wire between you and the resolver cannot be measured here  
Because `tcpdump` is not installed and cannot be installed without administrative rights  

What this proves  
What I saw is the replies  
What I did not see is the packets themselves  
And the difference has to be stated  

## What changes on your machine

Your resolver may or may not send the `ad` flag  
Public servers differ in supporting the subnet option  
And on a corporate network an internal resolver sees every query  

To find out who you use, run `dig` without `@` and read the `SERVER` line  
