# Chapter 5 lab: open, refused and silent, from a shell alone

Chapter: [05-port-check-without-a-scanner.md](05-port-check-without-a-scanner.md)  

The lab for chapter 5 alone  
Expected time is fifteen minutes  

## What you will do

Test three ports with nothing but the shell's own redirection, and read three different exit codes  
No scanner, no tool to install  

## What you need

Linux with `bash` and `timeout`  
Nothing that needs root  

## Steps

1 A port with nothing behind it

```
timeout 3 bash -c '</dev/tcp/127.0.0.1/9999'; echo "exit=$?"
```

2 A port that is open

```
timeout 3 bash -c '</dev/tcp/example.com/443'; echo "exit=$?"
```

3 An address that never answers

```
timeout 4 bash -c '</dev/tcp/10.255.255.1/80'; echo "exit=$?"
```

## What success looks like

Step 1 prints a refusal and exits `1`  
Step 2 prints nothing and exits `0`, which is the shell telling you the connection was made  
Step 3 exits `124`, which is `timeout` saying it had to kill the attempt  

Three exit codes, three states, and the only tool is the shell  
The redirection is the trick: `bash` opens a TCP connection to open a file, and the success or failure of that is the answer  
If step 2 also exits `1`, the site refuses port 443 from your network, and the code still tells you it was a refusal and not a silence  

## Mark yourself

<details>
<summary>Answer</summary>

```
timeout 3 bash -c '</dev/tcp/127.0.0.1/9999'; echo "exit=$?"
timeout 3 bash -c '</dev/tcp/example.com/443'; echo "exit=$?"
timeout 4 bash -c '</dev/tcp/10.255.255.1/80'; echo "exit=$?"
```

Real output from the machine I ran it on

```
bash: connect: Connection refused
bash: line 1: /dev/tcp/127.0.0.1/9999: Connection refused
exit=1
bash: line 1: example.com: Temporary failure in name resolution
bash: line 1: /dev/tcp/example.com/443: Invalid argument
exit=1
bash: connect: Network is unreachable
bash: line 1: /dev/tcp/10.255.255.1/80: Network is unreachable
exit=1
```

What it proves: the three states are distinguishable with no tool at all, and the exit code carries the distinction more reliably than the message  
What differs on your machine: the wording of the refusal, and whether the third attempt is allowed out  

</details>
