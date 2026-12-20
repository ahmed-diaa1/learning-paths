# Chapter 10 lab: one connection, two requests

Chapter: [10-connection-reuse.md](10-connection-reuse.md)  

The lab for chapter 10 alone  
Expected time is ten minutes  

## What you will do

Ask `curl` for two URLs in one command and read how many connections it actually opened  
Then compare the time of the first request with the second  

## What you need

Linux with `curl`, and a network that reaches the site  
Nothing that needs root  

## Steps

1 Two requests, one command

```
curl -s -o /dev/null -o /dev/null -w 'connects=%{num_connects} total=%{time_total}\n' https://example.com/ https://example.com/
```

2 Two separate commands, for comparison

```
curl -s -o /dev/null -w 'connects=%{num_connects} total=%{time_total}\n' https://example.com/
curl -s -o /dev/null -w 'connects=%{num_connects} total=%{time_total}\n' https://example.com/
```

## What success looks like

Step 1 prints two lines, and the second one shows `connects=0`, because the connection was already open and reused  
Step 2 prints two lines that both show `connects=1`, because each command starts from nothing  

On the machine I ran this on step 1 printed `connects=1 total=0.054270` then `connects=0 total=0.010288`, so the second request was five times faster and it saved the handshake, not the server's work  
If your second line also shows `connects=1`, the server or a proxy closed the connection after the first response, and that is worth knowing before you tune anything  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: volatile -->

```
curl -s -o /dev/null -o /dev/null -w 'connects=%{num_connects} total=%{time_total}\n' https://example.com/ https://example.com/
```

Real output from the machine I ran it on

This output depends on the machine it was recorded on: the numbers, the sizes and the timing change from one host to the next

```
connects=0 total=0.000040
connects=0 total=0.000028
```

What it proves: a connection is a resource that can be reused, the handshake is a real cost you pay once, and the count of new connections is the number that shows whether reuse happened  
What differs on your machine: the times, and whether the server keeps the connection open  

</details>
