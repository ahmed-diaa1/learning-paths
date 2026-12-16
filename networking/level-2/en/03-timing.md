# 3 How the time spreads across the stages of a request

Chapter lab: [03-timing-lab.md](03-timing-lab.md)  

## The situation

Someone says the site is slow and cannot say which part  
And the first question is the split across the stages before anything changes  

## The command and its output

```
curl -s -o /dev/null -w 'dns=%{time_namelookup} tcp=%{time_connect} tls=%{time_appconnect} ttfb=%{time_starttransfer}\n' https://example.com
```

Real output  

```
dns=0.022985 tcp=0.028943 tls=0.072965 ttfb=0.083946
```

## What it proves and what it does not

What it proves  
The name took 23 milliseconds  
The connection 29  
The handshake 73  
And the first byte 84  

And the gaps between stages  
The handshake alone is about 44 milliseconds  
The largest single part of the journey  

What it does not prove  
It does not prove the whole page takes that time  
This measures one request, not every file in the page  

## What breaks it

The order is not always top to bottom  
With the name in cache its figure nears zero and the gap shows up in the handshake  
And with a reused connection the connection and handshake vanish from the arithmetic  

And the case where the command lies  
If the reply came from a cache in the middle  
`ttfb` can look tiny while the origin is slow  

## Exercise

Take two measurements of the same site  
One with the cache bypassed and one ordinary  
And say which stage was affected  

<details>
<summary>Answer</summary>

```
curl -s -o /dev/null -w 'plain dns=%{time_namelookup} tls=%{time_appconnect}\n' https://example.com
curl -s -o /dev/null -H 'Cache-Control: no-cache' -w 'nocache dns=%{time_namelookup} tls=%{time_appconnect}\n' https://example.com
```

Real output  

```
plain dns=0.000420 tls=0.050417
nocache dns=0.000391 tls=0.049852
```

The name stage is near zero in both cases because it is cached  
And the handshake was unaffected because the cache does not cover it  

So what the cache changes is content, not the handshake  
Which is why the handshake is the first suspect on any slow site  

</details>
