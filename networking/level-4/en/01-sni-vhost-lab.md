# Chapter 1 lab: the name in the handshake and the name in the request

Chapter: [01-sni-vhost.md](01-sni-vhost.md)  

The lab for chapter 1 alone  
Expected time is fifteen minutes  

## What you will do

Ask one server for a certificate while claiming a name that is not its own, and see which certificate it hands back  
Then point a name at an address yourself and make a request that succeeds without touching DNS  

## What you need

Linux with `openssl`, `curl`, `dig`  
Nothing that needs root  

## Steps

1 Find the address

```
dig +short example.com A | head -1
```

2 Ask for the certificate while claiming a name the server does not host

```
openssl s_client -connect 104.20.23.154:443 -servername wrong.example.com </dev/null 2>/dev/null | grep -E 'subject=|issuer=' | head -2
```

3 Send a request to a name you resolved yourself

```
curl -sI --resolve example.com:443:104.20.23.154 https://example.com/ | head -2
```

## What success looks like

Step 2 prints the certificate the server falls back to, which on the machine I ran this on was still `CN = example.com`, because that server answers everything with one certificate  
Step 3 prints `HTTP/2 200`, which proves the request was made to the address you named and not to one DNS gave you  

The two names are the point: SNI is the name inside the handshake and it decides which certificate comes back, the `Host` header is the name inside the request and it decides which site answers, and they are separate fields that can disagree  
If step 2 shows a certificate for a completely different site, you have found a server that hosts many names and picked the default one  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: needs-network -->

```
openssl s_client -connect 104.20.23.154:443 -servername wrong.example.com </dev/null 2>/dev/null | grep -E 'subject=|issuer=' | head -2
curl -sI --resolve example.com:443:104.20.23.154 https://example.com/ | head -2
```

Real output from the machine I ran it on

```
subject=CN = example.com
issuer=C = US, O = SSL Corporation, CN = Cloudflare TLS Issuing ECC CA 3
HTTP/2 200 
date: Wed, 16 Dec 2026 13:55:11 GMT
```

What it proves: the certificate comes back before any HTTP exists, the name that selects it is carried in the handshake, and `--resolve` is how you point a name at an address without DNS  
What differs on your machine: the address, and which certificate a server chooses to show you  

</details>
