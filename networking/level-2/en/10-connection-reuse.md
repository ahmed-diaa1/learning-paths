# 10 One connection is worth six

Chapter lab: [10-connection-reuse-lab.md](10-connection-reuse-lab.md)  

The handshake is the most expensive part of a first request  
And if every request opens a new connection the handshake repeats each time  

A tool that reuses the connection saves that whole part  

This chapter measures the gap between the two against the same site at the same moment  

## The exercise

### Step 1: Several requests on one connection

```
FMT='dns=%{time_namelookup} tcp=%{time_connect} tls=%{time_appconnect} ttfb=%{time_starttransfer} total=%{time_total}\n'
curl -s -o /dev/null -w "$FMT" https://example.com https://example.com https://example.com | tail -1
```

The command asks for the same address three times in one run  
And `tail -1` shows the last line, which is the third request  

Real output  

```
dns=0.000017 tcp=0.000017 tls=0.000017 ttfb=0.009719 total=0.009749
```

All three stages read 0.000017  
Meaning the name, the connection and the handshake never happened  
And the request itself finished in 9 milliseconds  

What this proves  
The third request travelled on the connection before it  
And the expensive part was paid once  

### Step 2: The same requests, each on a new connection

```
for i in 1 2 3; do curl -s -o /dev/null -w "$FMT" https://example.com; done
```

Every command here starts from scratch  
So a new connection and a new handshake  

Real output  

```
dns=0.000499 tcp=0.006043 tls=0.048808 ttfb=0.057955 total=0.058056
dns=0.000688 tcp=0.006467 tls=0.051040 ttfb=0.061306 total=0.061487
dns=0.000537 tcp=0.006421 tls=0.049982 ttfb=0.064002 total=0.064059
```

Each request took about 60 milliseconds  
And the handshake alone was about 50 of them  

What this proves  
Most of the time in a fresh request is not the content  
It is establishing the connection  

### Step 3: Compute the gap

A request on an existing connection took 9.7 milliseconds  
A request on a new connection took 58  
The difference is about six times  

What this proves  
Reuse is not a small optimisation  
It is the difference between six requests and one  

### Step 4: See the figures against the same site

Both cases in this exercise hit the same site  
So the difference is not the server or the network  
It is the connection alone  

What this proves  
One variable is being measured here  
And a verdict on that variable is sound while the rest is held still  

### Step 5: Try parallelism

```
TIMEFORMAT='elapsed=%3R'; time (for i in 1 2 3 4 5; do curl -s -o /dev/null https://example.com & done; wait)
```

The five commands run in the background at once  
And `wait` waits for all of them  

Real output  

```
elapsed=0.235
```

Five requests in 235 milliseconds  
Had each taken 60 alone the total would have been 300  

What this proves  
Parallelism saves time, but not in proportion to the count  
Because the connections compete for the same path  

### Step 6: See which protocol version was agreed

```
curl -s -o /dev/null -w 'alpn=%{scheme} http=%{http_version}\n' https://example.com
```

Real output  

```
alpn=HTTPS http=2
```

The connection agreed on version two  

What this proves  
The version is not always your choice  
The agreement happens in the handshake and the server states what it supports  

### Step 7: Tie this to load

A server serving a thousand clients opens a thousand connections  
If each client makes ten requests on one connection the load falls  
If each request opens a connection the load multiplies by ten  

What this proves  
Reuse is a decision on the client side  
And the server benefits without changing anything  
