# 7 A site sending incomplete headers

Chapter lab: [07-web-lab.md](07-web-lab.md)  

## The situation

A review of a site described as internal  
And the question is whether the headers that protect the browser are present  

## The command and its output

```
curl -s -D - -o /dev/null https://example.com | head -4
```

Real output  

```
HTTP/2 200 
date: Tue, 15 Dec 2026 13:44:49 GMT
content-type: text/html; charset=utf-8
server: cloudflare
```

## What it proves and what it does not

What it proves  
The reply is 200  
The server names itself in the `server` header  
And the content type is known  

What it does not prove  
It does not prove the site is protected  
No security header appears in those lines  
And their absence is not proof of a breach  

The headers that matter in a review  
`strict-transport-security` blocks plain HTTP  
`x-frame-options` blocks loading inside a frame  
And `x-content-type-options` blocks type guessing  

## What breaks it

A missing header does not mean protection is absent  
Protection may sit in another layer such as a proxy that adds it  
And whoever measures directly at the server will not see the proxy  

And the case where the command lies  
If the reply came from a cache  
the headers may be an old copy rather than the current one  

## Exercise

Count the three browser protection headers on two sites  
And compare them  

<details>
<summary>Answer</summary>

```
curl -s -D - -o /dev/null https://example.com | grep -ciE "strict-transport|x-frame|x-content"
curl -s -D - -o /dev/null https://github.com | grep -ciE "strict-transport|x-frame|x-content"
```

Real output  

```
0
3
```

The first site carries none of the three  
And the second carries all three  

And that gap is what goes in the review  
Not that the first is breached  
But that browser protection is not active on it  

</details>
