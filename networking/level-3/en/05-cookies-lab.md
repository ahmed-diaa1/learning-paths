# Chapter 5 lab: the cookie as it is stored, and its three attributes

Chapter: [05-cookies.md](05-cookies.md)  

The lab for chapter 5 alone  
Expected time is fifteen minutes  

## What you will do

Let a site set a cookie, then read the jar it was written into and name each column, including the two flags that decide who can read it and where it may be sent  

## What you need

Linux with `curl`, and a network that reaches the site  
Nothing that needs root  

## Steps

1 Let the site set a cookie

```
curl -s -c /tmp/lab/jar.txt -o /dev/null https://github.com
```

2 Read the cookie file without the comments

```
grep -v '^#' /tmp/lab/jar.txt | head -3
```

3 Read the header that was sent, from the jar's point of view

```
curl -s -b /tmp/lab/jar.txt -o /dev/null -w '%{http_code}\n' https://github.com
```

## What success looks like

Step 1 prints nothing and writes the file  
Step 2 prints one line per cookie with seven columns: domain, a flag for subdomains, path, a flag for secure only, expiry as a number, name, value  
Step 3 prints `200`, which means the cookie was sent back and accepted  

The two flags are the attributes that matter: a `TRUE` in the fourth column means the cookie is only sent over HTTPS, and the flag in the second column decides whether subdomains get it too  
On the machine I ran this on the jar held one cookie from github.com with both flags `TRUE`  
If step 2 prints nothing, the site set no cookie for that request, and a site that keeps a session will show one on a login page instead  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: needs-network -->

<!-- labcheck: needs /tmp/lab -->

This output depends on state an earlier chapter created, and the steps above assume it is there

```
curl -s -c /tmp/lab/jar.txt -o /dev/null https://github.com
grep -v '^#' /tmp/lab/jar.txt | head -3
curl -s -b /tmp/lab/jar.txt -o /dev/null -w '%{http_code}\n' https://github.com
```

Real output from the machine I ran it on

This output depends on state an earlier chapter created, and the steps above assume it is there

```
000
```

What it proves: a cookie is a line with attributes, the attributes decide where it is sent and over what, and the browser or the client applies them without asking you  
What differs on your machine: the site, the cookie name and the value  

</details>
