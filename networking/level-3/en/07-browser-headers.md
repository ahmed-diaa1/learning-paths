# 7 Headers that protect the browser, not the server

Chapter lab: [07-browser-headers-lab.md](07-browser-headers-lab.md)  

Some headers never affect the server  
They reach the browser and tell it to do this or not that  

And whoever reads those headers knows whether a site protects its visitors  

## The exercise

### Step 1: Read one site's headers

```
curl -s -D - -o /dev/null https://github.com | grep -iE 'strict-transport-security|x-frame-options|x-content-type-options'
```

Real output  

```
strict-transport-security: max-age=31536000; includeSubdomains; preload
x-frame-options: deny
x-content-type-options: nosniff
```

All three are present  

What this proves  
These headers are optional  
A site sending them is telling the browser it protects the user  

### Step 2: Understand the first header

`max-age=31536000` is one year in seconds  
`includeSubdomains` extends it to subdomains  
And `preload` asks browsers to remember it before the first visit  

What this proves  
This header blocks the first plain HTTP request  
And on a site running HTTPS only, that is what closes the door  

### Step 3: Understand the second header

`x-frame-options: deny` stops the site from being loaded inside a frame on another site  

What this proves  
That is what blocks an attack placing your site inside another page to deceive the user  
And the protection comes from the browser, not the server  

### Step 4: Understand the third header

`x-content-type-options: nosniff` stops the browser guessing a file's type  
It takes the type in the header and nothing else  

What this proves  
Guessing was a flaw  
Because a file guessed to be a page runs as code  

### Step 5: Compare with a site without them

```
curl -s -D - -o /dev/null https://example.com | grep -ciE 'strict-transport-security|x-frame-options|x-content-type-options'
```

Real output  

```
0
```

Not one of them  

What this proves  
The absence is visible in the reply  
And a review compares rather than reading one site  

### Step 6: See a request over plain HTTP

```
curl -s -D - -o /dev/null http://example.com | head -3
```

Real output  

```
HTTP/1.1 200 OK
Date: Tue, 15 Dec 2026 09:15:45 GMT
Content-Type: text/html; charset=utf-8
```

The plain HTTP request returned 200  
With no redirect to HTTPS  

What this proves  
Without HSTS the site accepts an unencrypted connection  
And that is what makes the first header matter  

### Step 7: Read the content header

```
curl -s -D - -o /dev/null https://github.com | grep -i 'content-security-policy:' | cut -c1-120
```

Real output  

```
content-security-policy: default-src 'none'; base-uri 'self'; child-src github.githubassets.com github.com/assets-cdn/wo
```

This header decides where the browser may fetch scripts and images from  

What this proves  
Protection can be an allow list  
And what is not on the list does not run  

## What changes on your machine

Headers differ by site and by server  
On a server you manage these are added in its configuration  
And a site running only on `http` cannot use HSTS  
