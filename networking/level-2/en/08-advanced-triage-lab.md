# Chapter 8 lab: one complaint, every tool on the same question

Chapter: [08-advanced-triage.md](08-advanced-triage.md)  

The lab for chapter 8 alone  
Expected time is twenty minutes  

## What you will do

Take one complaint, a site that does not load, and run the whole ladder on it in one pass  
Name, then port, then handshake, then first byte  
And write the answer in the shape the chapter asks for: which layer, with which figure  

## What you need

Linux with `dig`, `nc`, `curl`  
Nothing that needs root  

## Steps

1 The name

```
dig +short example.com A
dig example.com | grep -E 'status:' | head -1
```

2 The port

```
time nc -zv -w2 example.com 443 2>&1 | head -1
```

3 The handshake and the first byte

```
curl -s -o /dev/null -w 'dns=%{time_namelookup} connect=%{time_connect} tls=%{time_appconnect} first=%{time_starttransfer} total=%{time_total}\n' https://example.com/
```

## What success looks like

Step 1 prints addresses and a status of `NOERROR`  
Step 2 prints a line saying the port succeeded, and it comes back quickly  
Step 3 prints the five figures, and on a healthy site the total is small and the parts add up  

The answer you write is one line: name ok, port open, handshake about forty milliseconds, first byte at about fifty six  
If any step fails, stop there: the layer that failed is the answer, and the layers after it were never reached  
If step 2 says `succeeded` but step 3 fails, the problem is above the port, which is the distinction this chapter exists for  

## Mark yourself

<details>
<summary>Answer</summary>

```
dig +short example.com A
time nc -zv -w2 example.com 443 2>&1 | head -1
curl -s -o /dev/null -w 'dns=%{time_namelookup} connect=%{time_connect} tls=%{time_appconnect} first=%{time_starttransfer} total=%{time_total}\n' https://example.com/
```

Real output from the machine I ran it on

```
172.66.147.243
104.20.23.154
dns=0.000831 connect=0.006188 tls=0.043840 first=0.056371 total=0.056422
```

What it proves: one case, four measurements, and a written answer that names a layer instead of an opinion  
What differs on your machine: the addresses and the figures  

</details>
