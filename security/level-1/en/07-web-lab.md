# Chapter 7 lab: the headers a site sends, and the cookie it leaves

Chapter: [07-web.md](07-web.md)  

The lab for chapter 7 alone  
Expected time is fifteen minutes  

## What you will do

Read the response headers of one site and look for the ones that change what a browser is allowed to do  
Then let the site set a cookie and read what it wrote, including its flags  

## What you need

Linux with `curl`, and a network that reaches the site  
Nothing that needs root  

## Steps

1 The headers

```
curl -sI https://example.com | head -6
```

2 Let the site leave a cookie and read the jar

```
curl -s -c /tmp/lab/cookies.txt -o /dev/null https://github.com
grep -v '^#' /tmp/lab/cookies.txt | head -3
```

## What success looks like

Step 1 prints the status line and headers, and whether they include `content-security-policy`, `strict-transport-security` or `x-frame-options` depends on the site  
Step 2 prints the cookie file's lines without the comments, and each line has the domain, a flag, the path, a flag, an expiry and the value  

The two flag columns are `Secure` and `HttpOnly`, and a cookie without them is one a script on the page can read and send over plain HTTP  
On the machine I ran this on the jar held one cookie from github.com with the flags as two `TRUE` columns, so both protections were on  
If step 1 shows no security headers at all, that is the finding, and the chapter lists what each missing one allows  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: needs-network -->

<!-- labcheck: needs /tmp/lab -->

This output depends on state an earlier chapter created, and the steps above assume it is there

```
curl -sI https://example.com | head -6
curl -s -c /tmp/lab/cookies.txt -o /dev/null https://github.com
grep -v '^#' /tmp/lab/cookies.txt | head -3
```

Real output from the machine I ran it on

```
HTTP/2 200 
date: Wed, Dec 16 13:53:09 GMT
content-type: text/html; charset=utf-8
server: cloudflare
last-modified: Thu, Dec 10 2026 21:00:20 GMT
.github.com	TRUE	/	TRUE	1828965396	_octo	GH1.1.1022112638.1797429396
```

What it proves: headers are the site's instructions to the browser and they arrive before any content, and a cookie is a line of text with attributes that decide who can read it and where it may be sent  
What differs on your machine: the site, the headers it sends and the cookie value  

</details>
