# 3 The time spent before the first byte

Chapter lab: [03-time-before-first-byte-lab.md](03-time-before-first-byte-lab.md)  

Before any connection starts, one question has to be answered  
Which address  

That time is not zero  
It counts inside the time you wait for a page  
And when the server being asked is not there, the time is far larger  

This chapter measures that time in numbers from the machine  
and shows the gap between an answer already held and one fetched from scratch  

## The exercise

### Step 1: Time a query that is already cached

```
TIMEFORMAT='elapsed=%3R'
for i in 1 2 3 4 5; do time dig +short github.com A >/dev/null; done
```

`TIMEFORMAT` makes `time` print seconds to three decimals  
The loop asks for the same name five times  

Real output  

```
elapsed=0.018
elapsed=0.009
elapsed=0.019
elapsed=0.018
elapsed=0.009
```

Five runs all under 20 milliseconds  
That time includes starting the process, not only the query  

What this proves  
A query whose answer is already held at the resolver costs almost nothing  
These numbers are the floor you compare everything else against  

### Step 2: Read the time the server itself reports

```
dig github.com A +stats | grep -E 'Query time|SERVER'
```

Real output  

```
;; Query time: 8 msec
;; SERVER: 172.21.0.1#53(172.21.0.1) (UDP)
```

That number comes from inside `dig`  
From the moment the query left to the moment the reply arrived  
Without the process startup cost  

A second query right after returns `Query time: 0 msec`  
Meaning less than one millisecond  

What this proves  
The gap between 8 and 0 is not the network  
It is that the second reply came from the machine's own cache  

### Step 3: Time a query that is not cached

```
n=$(head -c6 /dev/urandom | od -An -tx1 | tr -d ' \n')
dig +stats "$n.github.com" A | grep -E 'status:|Query time'
```

The first line builds a random name no cache can hold  
The second asks for it  

Real output  

```
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 7368
;; Query time: 12 msec
```

12 milliseconds  
Above zero, but not by much  

What this proves  
The whole chain from the root to the server that owns the name costs about ten milliseconds  
Because the resolver keeps the path in cache, not only the answer  

### Step 4: Ask a server that is not there

```
time dig @192.0.2.1 github.com A +time=2 +tries=1
```

The address `192.0.2.1` belongs to a range reserved for documentation and is not on the internet  
`+time=2` says wait two seconds  
`+tries=1` says try once  

Real output  

```
;; communications error to 192.0.2.1#53: timed out
;; no servers could be reached

real	0m2.009s
```

The query sat for exactly two seconds and then failed clearly  

What this proves  
The wait is not time lost in the network  
It is time the client spends waiting for a reply that never comes  
And the number you set is what fixes the length of that wait  

### Step 5: Raise the attempts and watch the wait repeat

```
dig @192.0.2.1 github.com A +time=1 +tries=2
```

Real output  

```
;; communications error to 192.0.2.1#53: timed out
;; communications error to 192.0.2.1#53: timed out
```

The line repeats twice  
Each attempt carries its own wait  

What this proves  
The attempt count multiplies the wait  
And a machine with a dead server in `resolv.conf` sits waiting for seconds before trying the next one  

### Step 6: Compare two public servers

```
for s in 1.1.1.1 8.8.8.8; do dig @$s github.com A +stats | grep 'Query time'; done
```

Real output  

```
;; Query time: 4 msec
;; Query time: 16 msec
```

Same query against two servers  
Four milliseconds for the first and sixteen for the second  

What this proves  
Distance and path matter  
And the server nearest you is not always the one answering fastest  

### Step 7: Connect the time to what you feel

When a page takes two seconds before it starts loading  
the cause can be one DNS query sitting and waiting  
and the evidence is that the query alone takes the same two seconds  

What this proves  
Measuring the layer below saves you guessing at the layer above  

## What changes on your machine

Your numbers will differ by your distance from the servers  
`Query time` on the first query will always be higher than on the ones after it  
And on a network with a dead server in `resolv.conf` you will see that wait on every page  

To find out exactly who you are waiting for, run `dig` without `@` and read the `SERVER` line  
