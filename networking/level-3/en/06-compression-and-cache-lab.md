# Chapter 6 lab: the same page, two sizes

Chapter: [06-compression-and-cache.md](06-compression-and-cache.md)  

The lab for chapter 6 alone  
Expected time is fifteen minutes  

## What you will do

Download one page twice, once as it comes and once with compression asked for, and compare the bytes  
Then read the header that says the bytes were compressed, and the header that says how long they may be kept  

## What you need

Linux with `curl`  
Nothing that needs root  

## Steps

1 The size as it comes

```
curl -s -o /dev/null -w 'plain=%{size_download}\n' https://example.com/
```

2 The size with compression asked for

```
curl -s --compressed -o /dev/null -w 'compressed=%{size_download}\n' https://example.com/
```

3 The headers that explain both

```
curl -sI -H 'Accept-Encoding: gzip' https://example.com | grep -iE 'content-encoding|cache-control|etag' | head -3
```

## What success looks like

Step 1 prints a size, 577 bytes on the machine I ran this on  
Step 2 prints a smaller size for the same page, 334 here  
Step 3 prints `content-encoding: gzip` and any caching headers the site sends  

The saving is the point of the request header: the client says what it can unpack and the server decides  
A page that does not shrink may already be compressed, or the server may not compress that type at all  
If step 2 prints the same size as step 1, the server ignored the request and that is worth knowing before you tune anything  

## Mark yourself

<details>
<summary>Answer</summary>

```
curl -s -o /dev/null -w 'plain=%{size_download}\n' https://example.com/
curl -s --compressed -o /dev/null -w 'compressed=%{size_download}\n' https://example.com/
curl -sI -H 'Accept-Encoding: gzip' https://example.com | grep -iE 'content-encoding|cache-control|etag' | head -3
```

Real output from the machine I ran it on

```
plain=577
compressed=334
content-encoding: gzip
```

What it proves: compression is negotiated in a header, the wire bytes change and the page does not, and the caching headers decide what happens on the next request  
What differs on your machine: the sizes, and which caching headers the site sends  

</details>
