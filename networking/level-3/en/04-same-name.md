# 4 The same name, different answers

Chapter lab: [04-same-name-lab.md](04-same-name-lab.md)  

One name yields more than one address, and the address you get is not necessarily the one someone else gets.  

That is not a bug, it is the design, and misunderstanding it makes people think DNS is lying.  

## Why the answers differ

Three reasons. The domain has more than one address and the server returns them in a different order each time, which is called **round robin**. A distribution network called a **CDN** answers with an address near you geographically, so someone in Cairo gets one address and someone in Berlin gets another. And every resolver has a cache whose remaining time differs from moment to moment.  

## The lab

### Step 1: ask two different servers

```
dig +short @1.1.1.1 example.com | head -3
dig +short @8.8.8.8 example.com | head -3
```

The `@` sign picks the resolver you ask.  

Real output:  

```
104.20.23.154
172.66.147.243
```

```
172.66.147.243
104.20.23.154
```

The same two addresses in a different order.  

What this proves: the order is not fixed, the client usually takes the first one, and both are correct while the client spreads the load between them.  

### Step 2: read the cache time

```
dig +noall +answer example.com A | head -2
```

Real output:  

```
example.com.		300	IN	A	172.66.147.243
example.com.		300	IN	A	104.20.23.154
```

The 300 is the cache time in seconds, five minutes.  

What this proves: a change to the address does not reach everyone at once, it arrives when those five minutes expire at each resolver. A large value like 86400 makes the change take a full day.  

### Step 3: repeat the question and watch the number

```
dig +noall +answer example.com A | head -1
sleep 5
dig +noall +answer example.com A | head -1
```

The number in the second column falls with time.  

What this proves: that number is not fixed, it is the time remaining rather than the total, and the gap between two readings tells you when the cache refreshes.  

### Step 4: know the address is not necessarily one machine

The address you get may belong to a distribution network, and the same address is served from many places in the world at once, which is called **anycast**.  

What this proves: one address does not mean one server, and where you sit in the network decides which server answers you. It is also why timing from one place does not describe what everyone else experiences.  

## Wrong ideas

DNS is broken because the order differs each time. The different order is how the load gets spread, and the real mistake is depending on a fixed order.  

The same name means the same server. It can be twenty servers in twenty countries, and the name is just the entrance to them.  

## What will differ on your machine

The addresses, the order and the numbers. What stays is asking more than one resolver before concluding.  

## Something that makes a difference

When someone says a site is slow for them and fast for you, compare the cache time and the address each of you receives. You may be talking to two different servers without either of you knowing.  
