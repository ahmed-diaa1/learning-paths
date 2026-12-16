# Chapter 10 lab: the service will not start and four layers say why

Chapter: [10-troubleshooting.md](10-troubleshooting.md)  

The lab for chapter ten alone  
It does not need the chapters after it  
Expected time is twenty minutes  

## What you will do

Break one thing on purpose: a port already taken  
Then walk the ladder from the top, one layer at a time, and stop at the first layer that answers  
The point is not the fix, it is the order  

## What you need

Linux with `python3`, `ss`, `kill`, `cat`  
Nothing that needs root  

## Steps

1 Write two tiny programs, one that holds a port and one that wants it

```
mkdir -p /tmp/lab/svc && cd /tmp/lab/svc
printf 'import socket, time\ns = socket.socket()\ns.bind(("127.0.0.1", 18080))\ns.listen(5)\nprint("holding 18080", flush=True)\ntime.sleep(60)\n' > hold.py
printf 'import socket\ns = socket.socket()\ns.bind(("127.0.0.1", 18080))\ns.listen(5)\nprint("service up", flush=True)\n' > svc.py
```

2 Start the holder, and take note of its number

```
python3 hold.py > hold.out 2>&1 &
HOLD=$!
sleep 1
echo "holder=$HOLD"
```

3 Layer one: is the service running?

```
python3 svc.py 2> err.log
echo "exit=$?"
```

4 Layer two: what did it say?

```
cat err.log
```

5 Layer three: who holds the port?

```
ss -ltnp | grep 18080
```

6 Remove the holder and try again

```
kill "$HOLD"
sleep 1
python3 svc.py &
sleep 1
ss -ltn | grep 18080
```

## What success looks like

Step 3 exits with `1` and prints nothing to the screen, because the error went to the file  
Step 4 shows a Python traceback whose last line is `OSError: [Errno 98] Address already in use`  
Step 5 shows one listening socket on `127.0.0.1:18080` with a process name and a process number, and that number is the holder  
Step 6 prints `service up` and one listening line with a different process number  

If step 5 prints nothing while step 4 still says the address is in use, the port is held by a process you cannot see, and `ss -ltnp` without rights hides the owner; that is itself the finding  
If step 6 still fails, the old socket is still in the table; `ss -ltn` tells you whether it is listening or in another state  

## Mark yourself

<details>
<summary>Answer</summary>

```
python3 hold.py > hold.out 2>&1 &
HOLD=$!
sleep 1
ss -ltnp | grep 18080
python3 svc.py 2> err.log; echo "exit=$?"
cat err.log
kill "$HOLD"; sleep 1
python3 svc.py & sleep 1; ss -ltn | grep 18080
```

Real output from the machine I ran it on

```
LISTEN 0      5          127.0.0.1:18080      0.0.0.0:*    users:(("python3",pid=1810,fd=4))
svc exit=1
Traceback (most recent call last):
  File "/tmp/lab/svc/svc.py", line 3, in <module>
    s.bind(("127.0.0.1", 18080))
OSError: [Errno 98] Address already in use
service up
```

What it proves: four layers answer four different questions, the second layer named the cause, and the third layer named the owner, so nobody had to guess  
What differs on your machine: the process numbers and the wording of the traceback if your Python is older  

</details>
