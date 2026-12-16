# 8 The body that gets sent and the limit that stops it

Chapter lab: [08-request-bodies-lab.md](08-request-bodies-lab.md)  

Not every request is a read  
Some requests send data in a body  

That body has a size  
The server has a limit  
And whoever passes the limit is refused or has part of their data swallowed  

## The exercise

### Step 1: Start a small server on your machine

```
python3 - <<'PY' &
import http.server, socketserver
class H(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        n=int(self.headers.get('Content-Length',0)); d=self.rfile.read(n)
        self.send_response(200); self.end_headers(); self.wfile.write(b'received %d\n' % len(d))
    def log_message(self,*a): pass
socketserver.TCPServer.allow_reuse_address=True
with socketserver.TCPServer(("127.0.0.1",8099),H) as s: s.serve_forever()
PY
```

This server reads the body length from the header and answers with what actually arrived  

What this proves  
The server knows the body size from a header before reading anything  
And the reply reports what arrived, not what was sent  

### Step 2: Send a small body

```
head -c 1024 /dev/zero > small.bin
curl -s -X POST --data-binary @small.bin http://127.0.0.1:8099/
```

Real output  

```
received 1024
```

What this proves  
The body arrived whole  
And the size in the header matched what the server read  

### Step 3: Send a bigger body

```
head -c 1048576 /dev/zero > big.bin
curl -s -X POST --data-binary @big.bin http://127.0.0.1:8099/
```

Real output  

```
received 1048576
```

A full megabyte arrived  

What this proves  
Size is not a problem in itself  
The limit is whatever the server sets in its configuration  

### Step 4: Measure the upload size and time

```
curl -s -o /dev/null -w 'up=%{size_upload} total=%{time_total}\n' -X POST --data-binary @big.bin http://127.0.0.1:8099/
```

Real output  

```
up=1048576 total=0.000963
```

A megabyte in under a millisecond  

What this proves  
This is measured on the same machine  
The time here is not the time of a real network  

### Step 5: Understand when a body becomes dangerous

A large body consumes memory on the server  
And if the server reads the whole body before checking its size  
One large request can take the service down  

What this proves  
A limit is not a nicety  
It is the difference between a service that holds and one that falls  

### Step 6: Look for the limit in configuration

Every server has a setting named for the body size limit  
And some refuse before reading while others read and then refuse  

What this proves  
Refusing early is the right way  
Because whoever reads first has already paid the cost before refusing  

### Step 7: State what could not be done

I did not cross a real limit because the server I wrote has none  
And testing a limit on a real server needs a configuration I do not have  

What this proves  
This chapter measures transport, not protection  
And protection needs a setting on the server itself  

## What changes on your machine

Your timings will be far larger because the distance is real  
Your limit depends on the server you use  
And to test a limit, run a server with a small setting and watch the refusal  
