# 6 Compression and caching decide size and time

Chapter lab: [06-compression-and-cache-lab.md](06-compression-and-cache-lab.md)  

The file coming down does not always arrive at its original size  
The server may send it compressed, or tell you not to send it at all  

Both are governed by headers  
And whoever reads the headers knows why a page is fast or slow  

## The exercise

### Step 1: Ask without compression

```
curl -s -o /dev/null -w 'size=%{size_download} total=%{time_total} code=%{http_code}\n' -H 'Accept-Encoding: identity' https://example.com
```

The header `Accept-Encoding: identity` means send the file as it is  

Real output  

```
size=577 total=0.065501 code=200
```

577 bytes in 65 milliseconds  

What this proves  
This is the page's original size  
And this time is the reference  

### Step 2: Ask for compression

```
curl -s -o /dev/null -w 'size=%{size_download} total=%{time_total} code=%{http_code}\n' -H 'Accept-Encoding: gzip' https://example.com
```

Real output  

```
size=401 total=0.058790 code=200
```

Size fell from 577 to 401  
And the time fell a little too  

What this proves  
Compression trades a little processor work for size  
And on a small page the saving is small  

### Step 3: See the header saying it is compressed

```
curl -s -D - -o /dev/null -H 'Accept-Encoding: gzip' https://example.com | head -14
```

`-D -` prints the response headers  

Real output, trimmed  

```
HTTP/2 200 
server: cloudflare
last-modified: Sat, 12 Dec 2026 13:58:34 GMT
age: 3400
cf-cache-status: HIT
content-encoding: gzip
alt-svc: h3=":443"; ma=86400
```

`content-encoding: gzip` says the content is compressed  
`age: 3400` says this copy is 3400 seconds old  
And `cf-cache-status: HIT` says the reply came from a cache  

What this proves  
The server tells you where the reply came from  
And the reply may never have touched the origin at all  

### Step 4: See cache headers on another site

```
curl -s -D - -o /dev/null https://github.com | grep -iE 'etag|cache-control' | head -3
```

Real output  

```
etag: W/"39f558c42ea4e4d9e3d47eb76d36a720"
cache-control: max-age=0, private, must-revalidate
```

`etag` is a fingerprint of this copy of the page  
And `cache-control` says do not store it, check every time  

What this proves  
Caching is not one decision  
Every site sets it with different headers  

### Step 5: Use the fingerprint to save the download

```
ET=$(curl -s -D - -o /dev/null https://github.com | grep -i '^etag:' | tr -d '\r' | cut -d' ' -f2)
curl -s -o /dev/null -w 'size=%{size_download} total=%{time_total} code=%{http_code}\n' -H "If-None-Match: $ET" https://github.com
```

The first line takes the fingerprint from the reply  
The second sends it back to tell the server I already hold this copy  

Real output  

```
size=0 total=0.080302 code=304
```

Zero bytes  
Code 304  
Time 80 milliseconds  

What this proves  
The server answered 304, meaning nothing changed  
And the client saved the whole content  

### Step 6: Read the time that remained

80 milliseconds for zero bytes  
So that time is all round trip  

What this proves  
Caching saves size, not the journey  
And a long journey stays long  

### Step 7: Tie this to a real page

A page in a browser holds dozens of files  
Each file has its own cache headers  
And measuring one file does not measure the page  

What this proves  
These figures belong to one request  
Judging a site's speed needs every file measured  

## What changes on your machine

Sizes differ with content  
Compression may be `br` instead of `gzip` depending on the server  
And sites without compression show the same size in both cases  
