# Chapter 4 lab: every listener, and the process behind it

Chapter: [04-who-listens.md](04-who-listens.md)  

The lab for chapter 4 alone  
Expected time is fifteen minutes  

## What you will do

Count the listeners on the machine, add one of your own, and tie each one you can see to the program that opened it  
The count is the fact and the process is the answer  

## What you need

Linux with `ss`, `python3`  
Nothing that needs root  

## Steps

1 Count the listeners

```
ss -ltn | grep -c LISTEN
```

2 Add one of your own

```
cd /tmp && python3 -m http.server 8031 >/dev/null 2>&1 &
sleep 1
ss -ltnp | grep 8031
```

3 Look at a listener you cannot name

```
ss -ltn | head -3
```

## What success looks like

Step 1 prints a count  
Step 2 prints your listener with `users:(("python3",pid=...))` and the count would be one higher  
Step 3 prints the table without process names, which is what you see for a socket owned by another user  

The pair of steps two and three is the lesson: `-p` shows the owner only when you are allowed to see it, and a listener with no name is a question rather than a gap  
If every row in step 3 shows a process name when you add `-p`, then every listener on your machine is yours, which is a small and quiet machine  
A listener on `0.0.0.0` is reachable from anywhere the network allows, and one on `127.0.0.1` is not, and that field is the first thing to read in the table  

## Mark yourself

<details>
<summary>Answer</summary>

```
ss -ltn | grep -c LISTEN
cd /tmp && python3 -m http.server 8031 >/dev/null 2>&1 &
sleep 1
ss -ltnp | grep 8031
```

Real output from the machine I ran it on

```
2
LISTEN 0      5            0.0.0.0:8031      0.0.0.0:*    users:(("python3",pid=...,fd=4))
```

What it proves: the table is a list of facts, the owner is a second list you may or may not be allowed to read, and the address column decides who can reach it  
What differs on your machine: the count and the process number  

</details>
