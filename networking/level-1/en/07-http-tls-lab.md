# Chapter 7 lab: the connection is open, now read what is inside it

Chapter: [07-http-tls.md](07-http-tls.md)  

The lab for chapter 7 alone  
Expected time is fifteen minutes  

## What you will do

Read the response headers of one HTTPS request without downloading the page  
Then open the TLS connection by hand and read the certificate the server presents  

## What you need

Linux with `curl`, `openssl`, and a network that reaches the site  
Nothing that needs root  

## Steps

1 Read the headers only

```
curl -sI https://example.com | head -5
```

2 Read the certificate the server presents

```
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | grep -E 'subject=|issuer=|Protocol|Cipher' | head -4
```

3 Read which protocol and cipher were agreed

```
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | grep -E '^New,|^    Protocol' | head -3
```

## What success looks like

Step 1 prints a status line such as `HTTP/2 200` and then headers with names and values  
Step 2 prints the subject, the issuer, the protocol and the cipher  
Step 3 prints the protocol and cipher line again, which is the agreement both ends made  

The `-servername` flag is what tells the server which name you want, and without it a server holding many sites would not know which certificate to present  
If step 1 fails with a certificate error, that is the chapter's other half: the name in the certificate did not match, or the chain did not verify, and `curl -v` shows which one  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: needs-network -->

```
curl -sI https://example.com | head -5
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | grep -E 'subject=|issuer=|Protocol|Cipher' | head -4
```

Real output from the machine I ran it on

```
HTTP/2 200 
date: Wed, 16 Dec 2026 13:53:09 GMT
content-type: text/html; charset=utf-8
server: cloudflare
last-modified: Thu, 10 Dec 2026 21:00:20 GMT
subject=CN = example.com
issuer=C = US, O = SSL Corporation, CN = Cloudflare TLS Issuing ECC CA 3
New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384
```

What it proves: the headers are plain text once the tunnel exists, and the certificate is the server's claim about who it is, signed by someone else  
What differs on your machine: the date, the server header if you ask a different site, and the issuer  

</details>
