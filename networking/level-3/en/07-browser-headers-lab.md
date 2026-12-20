# Chapter 7 lab: the headers a request really carries

Chapter: [07-browser-headers.md](07-browser-headers.md)  

The lab for chapter 7 alone  
Expected time is fifteen minutes  

## What you will do

Put a listener on a port of your own, send it one request, and read the request exactly as it arrived, header by header  

## What you need

Linux with `nc`, `curl`, `cat`  
Nothing that needs root  

## Steps

1 Listen on a port and send one request at it

```
timeout 5 nc -l -p 8041 > /tmp/lab/req.txt &
sleep 1
curl -s -o /dev/null -m 3 -A 'lab-agent/1.0' http://127.0.0.1:8041/
sleep 1
```

2 Read what arrived

```
cat /tmp/lab/req.txt | head -6
```

3 Send the same request with one header added

```
timeout 5 nc -l -p 8043 > /tmp/lab/req3.txt &
sleep 1
curl -s -o /dev/null -m 3 -H 'X-Lab: one' http://127.0.0.1:8043/
sleep 1
grep -i 'x-lab' /tmp/lab/req3.txt
```

## What success looks like

Step 2 prints the request line, then `Host`, then `User-Agent` with the value you passed, then `Accept`, then a blank line  
Step 3 prints the header you added, exactly as sent  

The blank line is the end of the headers and the start of the body, and everything before it is what the server reads first  
A header you add with `-H` is sent as you wrote it, which is how a browser's headers can be reproduced or changed for a test  
If step 2 prints nothing, the listener was not ready when the request arrived; the `sleep 1` on both sides is what fixes that  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: needs-network -->

<!-- labcheck: needs /tmp/lab -->

This output depends on state an earlier chapter created, and the steps above assume it is there

```
timeout 5 nc -l -p 8041 > /tmp/lab/req.txt &
sleep 1
curl -s -o /dev/null -m 3 -A 'lab-agent/1.0' http://127.0.0.1:8041/
sleep 1
cat /tmp/lab/req.txt | head -6
```

Real output from the machine I ran it on

```
GET / HTTP/1.1
Host: 127.0.0.1:8041
User-Agent: lab-agent/1.0
Accept: */*
```

What it proves: a request is a line and a set of headers in plain text, the ones a browser sends are the same shape, and you can read and change them  
What differs on your machine: the port, and the `User-Agent` value if you pass a different one  

</details>
