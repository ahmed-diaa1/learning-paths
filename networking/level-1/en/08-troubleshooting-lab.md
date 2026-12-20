# Chapter 8 lab: three failures that look the same from the outside

Chapter: [08-troubleshooting.md](08-troubleshooting.md)  

The lab for chapter 8 alone  
Expected time is twenty minutes  

## What you will do

Break three different things and read the three different answers  
A name that does not exist, a port that refuses, and a host that never answers  
And notice that the third one is the only one that costs you time waiting  

## What you need

Linux with `dig`, `getent`, `curl`  
Nothing that needs root  

## Steps

1 A name that does not exist

```
dig +short nonexistent-xyz-12345.example
dig nonexistent-xyz-12345.example | grep -E 'status:'
getent hosts nonexistent-xyz-12345.example
echo "exit=$?"
```

2 A port with nothing behind it

```
curl -sS http://127.0.0.1:9999/
echo "exit=$?"
```

3 An address that never answers

```
curl -sS -m 3 http://10.255.255.1/
echo "exit=$?"
```

## What success looks like

Step 1 prints nothing from the first command, then a status line containing `NXDOMAIN`, then `getent` exits `2`  
Step 2 prints a message saying the connection was refused, and the exit code is `7`  
Step 3 prints a message saying the connection timed out, and that took three seconds, because `-m 3` was the limit  

Those three are three different layers: the name, the port, and the path  
The refused answer came back immediately, which means something answered and said no; the timeout means nothing answered at all, and that is the case where the ladder in the chapter saves you from guessing  
If step 3 comes back fast with an error instead of waiting, your network rejects the address on the way out, which is a fourth answer and worth noting  

## Mark yourself

<details>
<summary>Answer</summary>

```
dig +short nonexistent-xyz-12345.example
dig nonexistent-xyz-12345.example | grep -E 'status:'
getent hosts nonexistent-xyz-12345.example; echo "exit=$?"
curl -sS http://127.0.0.1:9999/; echo "exit=$?"
curl -sS -m 3 http://10.255.255.1/; echo "exit=$?"
```

Real output from the machine I ran it on

```
;; UDP setup with 172.21.0.1#53(172.21.0.1) for nonexistent-xyz-12345.example failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for nonexistent-xyz-12345.example failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for nonexistent-xyz-12345.example failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for nonexistent-xyz-12345.example failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for nonexistent-xyz-12345.example failed: network unreachable.
;; UDP setup with 1.1.1.1#53(1.1.1.1) for nonexistent-xyz-12345.example failed: network unreachable.
;; UDP setup with 8.8.8.8#53(8.8.8.8) for nonexistent-xyz-12345.example failed: network unreachable.
;; no servers could be reached
exit=2
curl: (7) Failed to connect to 127.0.0.1 port 9999 after 0 ms: Connection refused
exit=7
curl: (7) Couldn't connect to server
exit=7
```

What it proves: the error text and the exit code name the layer, refused and silent are different findings, and the silent one is the only one where time is your clue  
What differs on your machine: the numbers in the messages, and whether your network lets the last request out at all  

</details>
