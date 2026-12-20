# Chapter 5 lab: a service is listening and nobody can reach it

Chapter: [05-tcp-udp-ports.md](05-tcp-udp-ports.md)  

The lab for chapter 5 alone  
Expected time is fifteen minutes  

## What you will do

Start a real listener on a port of your own  
Find it from the outside with `ss`, and tie it to the program that opened it  
Then ask the question the chapter is about: is it listening on the loopback only, or on every address  

## What you need

Linux with `python3`, `ss`, `curl`  
Nothing that needs root, and port 8011 needs no privilege  

## Steps

1 Start a listener

```
cd /tmp && python3 -m http.server 8011 >/dev/null 2>&1 &
sleep 1
```

2 Find it and name its owner

```
ss -ltnp | grep 8011
```

3 Reach it, then stop it

```
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8011/
pkill -f 'http.server 8011'
```

## What success looks like

Step 2 prints one `LISTEN` line with `0.0.0.0:8011` as the local address and `users:(("python3",pid=...))` naming the owner  
Step 3 prints `200`, then stops the server  

The local address is the important field: `0.0.0.0` means every interface, `127.0.0.1` means only this machine  
If step 2 prints `127.0.0.1:8011` instead, the program chose the loopback and no other machine can reach it, which is a different finding and not an error  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: needs-network -->

```
cd /tmp && python3 -m http.server 8011 >/dev/null 2>&1 &
sleep 1
ss -ltnp | grep 8011
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8011/
pkill -f 'http.server 8011'
```

Real output from the machine I ran it on

```
Terminated
LISTEN 0      5            0.0.0.0:8011      0.0.0.0:*    users:(("python3",pid=13,fd=3))
200
Terminated
```

What it proves: a listening port is an address and a number together, the state word says whether it is waiting for connections, and `ss` can name the program holding it  
What differs on your machine: the process number  

</details>
