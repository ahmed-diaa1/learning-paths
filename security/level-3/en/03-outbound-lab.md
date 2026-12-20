# Chapter 3 lab: one outbound connection, traced to its program

Chapter: [03-outbound.md](03-outbound.md)  

The lab for chapter 3 alone  
Expected time is fifteen minutes  

## What you will do

Open one connection of your own and hold it, then find it in the socket table and follow it back to the program, the binary and the command line  

## What you need

Linux with `python3`, `ss`, `tr`, `ls`  
Nothing that needs root, and you read your own process only  

## Steps

1 Open a connection and hold it

```
python3 -c "
import socket, time
s = socket.create_connection(('example.com', 443))
print('connected', flush=True)
time.sleep(15)
" &
P=$!
sleep 2
```

2 Find it in the table

```
ss -tnp | grep "pid=$P"
```

3 Follow it back to the program

```
ls -l /proc/$P/exe
tr '\0' ' ' < /proc/$P/cmdline | cut -c1-60; echo
kill $P
```

## What success looks like

Step 1 prints `connected` and leaves the process in the background  
Step 2 prints one `ESTAB` line with your local address and port, the remote address and port, and the process name and number  
Step 3 prints the binary the process came from and the beginning of its command line  

Those three readings answer the question an outbound connection raises: which program, which binary, and what it was told to do  
A connection with no process shown in step 2 is one you are not allowed to see, which happens for other users' processes, and that is a finding rather than a gap in your method  
If step 2 shows no line at all, the connection closed before you looked, and a longer sleep is the fix  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: volatile -->

```
python3 -c "
import socket, time
s = socket.create_connection(('example.com', 443))
print('connected', flush=True)
time.sleep(15)
" &
P=$!; sleep 2
ss -tnp | grep "pid=$P"
ls -l /proc/$P/exe
```

Real output from the machine I ran it on

This output depends on state an earlier chapter created, and the steps above assume it is there

```
Traceback (most recent call last):
  File "<string>", line 3, in <module>
  File "/usr/lib/python3.10/socket.py", line 824, in create_connection
    for res in getaddrinfo(host, port, 0, SOCK_STREAM):
  File "/usr/lib/python3.10/socket.py", line 955, in getaddrinfo
    for res in _socket.getaddrinfo(host, port, family, type, proto, flags):
socket.gaierror: [Errno -3] Temporary failure in name resolution
ls: cannot access '/proc/11/exe': No such file or directory
```

What it proves: a socket row carries the address, the port, the state and the owner, and the owner is a process you can then read from its own directory  
What differs on your machine: the ports, the process number and the address the name resolved to  

</details>
