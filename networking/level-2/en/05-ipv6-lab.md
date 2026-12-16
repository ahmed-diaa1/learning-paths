# Chapter 5 lab: the machine has an IPv6 address and still cannot use it

Chapter: [05-ipv6.md](05-ipv6.md)  

The lab for chapter 5 alone  
Expected time is ten minutes  

## What you will do

Look for an IPv6 address on your interfaces  
Ask whether a name has an IPv6 address at all  
Then try to reach it over IPv6 and read what happens  

## What you need

Linux with `ip`, `getent`, `curl`  
Nothing that needs root  

## Steps

1 Look at the addresses, both families

```
ip -br addr | head -3
```

2 Ask for the IPv6 address of a name

```
getent ahostsv6 example.com | head -2
```

3 Try to reach it over IPv6 only

```
curl -6 -s -o /dev/null -w '%{http_code}\n' https://example.com/
echo "exit=$?"
```

## What success looks like

Step 1 shows `::1` on the loopback, which is IPv6 and always there, and shows whether your real interface carries one  
Step 2 prints addresses if your resolver returns them  
Step 3 prints an HTTP code if IPv6 worked, and on the machine I ran this on it printed `000` with exit code `7`, because there is no IPv6 route out  

The pair of results is the chapter: the stack is present, the loopback has an address, and none of that means the machine can reach anything over IPv6  
If step 3 prints `200`, you have working IPv6 and the interesting question becomes why the name resolved to IPv4 first  

## Mark yourself

<details>
<summary>Answer</summary>

```
ip -br addr | head -3
getent ahostsv6 example.com | head -2
curl -6 -s -o /dev/null -w '%{http_code}\n' https://example.com/; echo "exit=$?"
```

Real output from the machine I ran it on

```
lo               UNKNOWN        127.0.0.1/8 ::1/128 
eth0             UP             172.20.7.214/16 
teql0            DOWN           
000
exit=7
```

What it proves: IPv6 exists on the machine and not on the path, the loopback address is not evidence of connectivity, and `000` is curl saying the request never became a request  
What differs on your machine: whether you have a global IPv6 address, and what step 2 prints  

</details>
