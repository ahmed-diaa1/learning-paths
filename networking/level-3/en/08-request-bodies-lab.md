# Chapter 8 lab: what a POST carries and where the body ends

Chapter: [08-request-bodies.md](08-request-bodies.md)  

The lab for chapter 8 alone  
Expected time is fifteen minutes  

## What you will do

Send a POST at a listener of your own and read the body as it arrived, including the two headers that tell the server how to read it  

## What you need

Linux with `nc`, `curl`, `cat`  
Nothing that needs root  

## Steps

1 Listen and post a form at the listener

```
timeout 5 nc -l -p 8042 > /tmp/lab/req2.txt &
sleep 1
curl -s -o /dev/null -m 3 -d 'user=ahmed&role=student' http://127.0.0.1:8042/login
sleep 1
```

2 Read the request, headers and body

```
cat /tmp/lab/req2.txt | head -8
```

3 Read the two headers that describe the body

```
grep -iE 'content-length|content-type' /tmp/lab/req2.txt
```

## What success looks like

Step 2 prints the request line `POST /login HTTP/1.1`, the `Host`, a `Content-Length: 23` and a `Content-Type` of `application/x-www-form-urlencoded`, then a blank line, then the body  
Step 3 prints those same two headers on their own  

The blank line separates the headers from the body, and `Content-Length` is how the server knows where the body ends  
Twenty three is the exact length of `user=ahmed&role=student`, and if the number and the body disagree the server waits or cuts, which is a class of bug worth recognising  
If you post a file instead with `--data-binary @file`, the `Content-Type` changes and the length grows, and both are still readable in the same two headers  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: needs-network -->

<!-- labcheck: needs /tmp/lab -->

This output depends on state an earlier chapter created, and the steps above assume it is there

```
timeout 5 nc -l -p 8042 > /tmp/lab/req2.txt &
sleep 1
curl -s -o /dev/null -m 3 -d 'user=ahmed&role=student' http://127.0.0.1:8042/login
sleep 1
cat /tmp/lab/req2.txt | head -8
```

Real output from the machine I ran it on

```
POST /login HTTP/1.1
Host: 127.0.0.1:8042
User-Agent: curl/7.81.0
Accept: */*
Content-Length: 23
Content-Type: application/x-www-form-urlencoded

user=ahmed&role=student
```

What it proves: a body is bytes after a blank line, its length and type are stated in headers, and the whole request is readable text on your own port  
What differs on your machine: the client version in `User-Agent` and the port  

</details>
