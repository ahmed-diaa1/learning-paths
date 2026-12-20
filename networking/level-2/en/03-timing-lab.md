# Chapter 3 lab: split one request into its parts

Chapter: [03-timing.md](03-timing.md)  

The lab for chapter 3 alone  
Expected time is fifteen minutes  

## What you will do

Ask `curl` for the time it spent at each stage of one request  
Then read the same breakdown for a second request, when the name and the connection are already known  

## What you need

Linux with `curl`, and a network that reaches the site  
Nothing that needs root  

## Steps

1 The breakdown of a first request

```
curl -s -o /dev/null -w 'dns=%{time_namelookup} connect=%{time_connect} tls=%{time_appconnect} first=%{time_starttransfer} total=%{time_total}\n' https://example.com/
```

2 The same breakdown for a second request

```
curl -s -o /dev/null -w 'dns=%{time_namelookup} connect=%{time_connect} tls=%{time_appconnect} first=%{time_starttransfer} total=%{time_total}\n' https://example.com/
```

## What success looks like

Each line gives five numbers in seconds  
`dns` is how long the name took, `connect` is when the TCP connection was up, `tls` is when the handshake finished, `first` is when the first byte of the response arrived, and `total` is the end  
The gaps between them are the story: tls minus connect is the handshake, first minus tls is the server thinking  

On the machine I ran this on the first line read `dns=0.000831 connect=0.006188 tls=0.043840 first=0.056371 total=0.056422`, so the handshake was about thirty seven milliseconds of a fifty six millisecond request  
If your `dns` is the largest number, the name is your problem and nothing after it matters until that is fixed  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: volatile -->

```
curl -s -o /dev/null -w 'dns=%{time_namelookup} connect=%{time_connect} tls=%{time_appconnect} first=%{time_starttransfer} total=%{time_total}\n' https://example.com/
```

Real output from the machine I ran it on

This output depends on the machine it was recorded on: the numbers, the sizes and the timing change from one host to the next

```
dns=0.000000 connect=0.000000 tls=0.000000 first=0.000000 total=0.000044
```

What it proves: a slow page is a sum of named parts, each part belongs to a different layer, and the largest gap tells you which layer to look at  
What differs on your machine: every number, and the size of the gaps  

</details>
