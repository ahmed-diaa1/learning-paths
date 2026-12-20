# Chapter 3 lab: what is listening, and which of it you put there

Chapter: [03-ports.md](03-ports.md)  

The lab for chapter 3 alone  
Expected time is fifteen minutes  

## What you will do

Count the listeners on your machine, then add one of your own and find it by name  
The point is to see the difference between a port you opened and a port something else opened for you  

## What you need

Linux with `ss`, `python3`  
Nothing that needs root  

## Steps

1 Count what is listening

```
ss -ltn | grep -c LISTEN
```

2 Start a listener of your own

```
cd /tmp && python3 -m http.server 8021 >/dev/null 2>&1 &
sleep 1
```

3 Find it, and count again

```
ss -ltnp | grep 8021
ss -ltn | grep -c LISTEN
```

4 Stop it and confirm the count went back

```
pkill -f 'http.server 8021'
sleep 1
ss -ltn | grep -c LISTEN
```

## What success looks like

Step 1 prints a count  
Step 3 prints one line for your listener with the process name and number, and a count one higher than step 1  
Step 4 prints the original count again  

The gap between the two counts is the question this chapter asks about every listener: who put it there  
If your count in step 1 is 0, your machine has nothing listening at all, which is a good state and worth knowing  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: not-reproducible -->

```
ss -ltn | grep -c LISTEN
cd /tmp && python3 -m http.server 8021 >/dev/null 2>&1 &
sleep 1
ss -ltnp | grep 8021
ss -ltn | grep -c LISTEN
pkill -f 'http.server 8021'
```

Real output from the machine I ran it on

```
0
LISTEN 0      5            0.0.0.0:8021      0.0.0.0:*    users:(("python3",pid=20,fd=3))
1
Terminated
```

What it proves: a listener is a program holding a port, the count is a fact you can compare before and after, and `-p` is what turns a port into a name  
What differs on your machine: the count, and the process number  

</details>
