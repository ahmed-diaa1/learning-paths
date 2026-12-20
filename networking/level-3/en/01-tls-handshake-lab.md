# Chapter 1 lab: read the handshake the two ends agreed on

Chapter: [01-tls-handshake.md](01-tls-handshake.md)  

The lab for chapter 1 alone  
Expected time is fifteen minutes  

## What you will do

Open a TLS connection by hand and read the three decisions the two ends made: the version, the cipher and the key exchange group  

## What you need

Linux with `openssl`, and a network that reaches the site  
Nothing that needs root  

## Steps

1 The version and the cipher

```
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | grep -E '^New,' | head -1
```

2 The key exchange group

```
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | grep -E 'Server Temp Key' | head -1
```

3 The certificate it presented

```
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | grep -E 'subject=' | head -1
```

## What success looks like

Step 1 prints a line naming the protocol and the cipher, `TLSv1.3` and `TLS_AES_256_GCM_SHA384` on the machine I ran this on  
Step 2 prints the group used for the key exchange, `X25519` with 253 bits here  
Step 3 prints the certificate subject  

Three lines, three decisions: how the traffic is encrypted, how the key was agreed, and who the server claims to be  
If step 1 says `TLSv1.2`, the server or your client does not offer 1.3, and the cipher name will be longer because 1.2 names a key exchange and an authentication method in the same string  
If step 2 prints nothing, your `openssl` is older than the option that reports it, and the cipher line still answers the question  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: needs-network -->

```
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | grep -E '^New,|Server Temp Key|subject=' | head -3
```

Real output from the machine I ran it on

```
Server Temp Key: X25519, 253 bits
New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384
subject=CN = example.com
```

What it proves: the handshake is a negotiation with three visible outcomes, and every one of them is a line you can read without a packet analyser  
What differs on your machine: the version if your client is older, and the group if the server prefers another  

</details>
