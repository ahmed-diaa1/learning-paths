# 9 Page time broken into its parts

Chapter lab: [09-page-time-broken-down-lab.md](09-page-time-broken-down-lab.md)  

When a page takes a long time, the first question is where the time goes  
Not in the reply  
Four stages come before the first byte arrives  

The name, the address, the handshake, and the request  

The tool that downloads the file measures all four  
And prints them on one line  

## The exercise

### Step 1: Measure the four stages

```
FMT='dns=%{time_namelookup} tcp=%{time_connect} tls=%{time_appconnect} ttfb=%{time_starttransfer} total=%{time_total} code=%{http_code}\n'
curl -s -o /dev/null -w "$FMT" https://github.com
```

`-w` prints the variables you name  
Each one is an instant measured from the start of the command  

Real output  

```
dns=0.006750 tcp=0.020756 tls=0.070021 ttfb=0.085449 total=0.166594 code=200
```

The name finished at 6 milliseconds  
TCP connected at 20  
The handshake completed at 70  
The first byte arrived at 85  
Everything finished at 166  

What this proves  
Each figure is an instant from the start  
Not the duration of its own part  

### Step 2: Compute each part's duration

DNS took 6 milliseconds  
TCP took 20 minus 6, so 14  
TLS took 70 minus 20, so 50  
The wait for the first byte took 15  
And the remaining download took 81  

What this proves  
The largest part here is the handshake, and the rest is downloading content  
And subtraction is what yields the real durations  

### Step 3: Compare another site

```
curl -s -o /dev/null -w "$FMT" https://example.com
```

Real output  

```
dns=0.007540 tcp=0.013405 tls=0.056725 ttfb=0.066549 total=0.066623 code=200
```

Here `total` is nearly equal to `ttfb`  
Meaning the whole reply arrived with the first byte  

What this proves  
A small page finishes at the same instant as its first byte  
And the gap between the two is the size of the content  

### Step 4: Repeat and watch the cache

```
curl -s -o /dev/null -w "$FMT" https://github.com
```

Real output  

```
dns=0.000501 tcp=0.013985 tls=0.062510 ttfb=0.077585 total=0.143568 code=200
```

The name time fell from 6 milliseconds to 0.5  
Everything else stayed put  

What this proves  
The cache saves one stage only  
The connection and the handshake repeat every time  

### Step 5: Make the tool reuse the connection

```
curl -s -o /dev/null -o /dev/null -w "$FMT" https://github.com https://github.com
```

This asks for the same address twice in one run  
`-o /dev/null` is repeated because each request needs an output  

Real output  

```
dns=0.000418 tcp=0.014167 tls=0.063861 ttfb=0.079318 total=0.159431 code=200
dns=0.000033 tcp=0.000033 tls=0.000033 ttfb=0.015918 total=0.029559 code=200
```

The second line carries three figures all at 0.000033  
Meaning the name, the connection and the handshake all happened at the same instant  
Because none of them happened at all  

What this proves  
The connection was used twice  
And the real saving comes from reuse, not from the cache  

### Step 6: Compare the HTTP version

```
curl -s --http1.1 -o /dev/null -w "$FMT" https://github.com
curl -s --http2 -o /dev/null -w "$FMT" https://github.com
```

Real output  

```
dns=0.000478 tcp=0.015506 tls=0.064054 ttfb=0.080934 total=0.145122 code=200
dns=0.000471 tcp=0.013926 tls=0.062593 ttfb=0.077481 total=0.142368 code=200
```

The gap between them is about one millisecond  

What this proves  
The version matters for concurrency, not for the time of a single request  
The difference shows when many requests run at once  

### Step 7: Read the figure that misleads

`total` measures from the start to the last byte  
And if the page carries images and other files this tool does not fetch them  

What this proves  
This figure is the time of one request  
Not the time of a whole page in a browser  

## What changes on your machine

Your numbers differ by distance from the server  
DNS will be faster with a local resolver  
And on a network with a proxy every figure changes  
