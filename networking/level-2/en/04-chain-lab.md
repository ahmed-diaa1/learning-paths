# Chapter 4 lab: the chain, not just the certificate

Chapter: [04-chain.md](04-chain.md)  

The lab for chapter 4 alone  
Expected time is ten minutes  

## What you will do

Count the certificates a server sends, then ask the machine whether it could verify the chain  
And read the difference between a certificate that looks right and a chain that verifies  

## What you need

Linux with `openssl`, and a network that reaches the site  
Nothing that needs root  

## Steps

1 Count what the server sends

```
openssl s_client -connect example.com:443 -servername example.com -showcerts </dev/null 2>/dev/null | grep -c 'BEGIN CERTIFICATE'
```

2 Ask for the verification result

```
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | grep -E 'Verify return code' | head -1
```

3 Look at who signed the certificate you were given

```
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | grep -E 'subject=|issuer=' | head -2
```

## What success looks like

Step 1 prints a count, four on the machine I ran this on, which means the server sent a chain and not a single certificate  
Step 2 prints `Verify return code: 0 (ok)`, which is the machine saying it built a path to a root it trusts  
Step 3 prints a subject and an issuer, and the issuer is not the subject, because the certificate was signed by someone else  

A chain that verifies means each certificate was signed by the one above it and the top one is trusted on your machine  
If step 2 prints a code other than 0, the number names the reason and `openssl verify` with the same certificates shows it more plainly  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: needs-network -->

```
openssl s_client -connect example.com:443 -servername example.com -showcerts </dev/null 2>/dev/null | grep -c 'BEGIN CERTIFICATE'
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | grep -E 'Verify return code' | head -1
```

Real output from the machine I ran it on

```
4
Verify return code: 0 (ok)
```

And the two names that are not the same

```
subject=CN = example.com
issuer=C = US, O = SSL Corporation, CN = Cloudflare TLS Issuing ECC CA 3
```

What it proves: a certificate is one link, the chain is what makes it meaningful, and verification is done by your machine against the roots it already trusts  
What differs on your machine: the count, if the server sends a different chain, and the issuer  

</details>
