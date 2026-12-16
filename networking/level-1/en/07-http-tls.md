# 7 An encrypted connection refused and the reason is the name

Chapter lab: [07-http-tls-lab.md](07-http-tls-lab.md)  

## The situation

A command line tool works on one machine and refuses on another  
The message mentions the certificate  
And the question is whether the certificate is wrong, the clock is wrong, or the name is wrong  

## The command and its output

```
echo | timeout 10 openssl s_client -connect example.com:443 -servername example.com -brief
```

Real output  

```
CONNECTION ESTABLISHED
Protocol version: TLSv1.3
Ciphersuite: TLS_AES_256_GCM_SHA384
Peer certificate: CN = example.com
Hash used: SHA256
Signature type: ECDSA
Verification: OK
Server Temp Key: X25519, 253 bits
```

## What it proves and what it does not

What it proves  
The connection opened and reached encryption  
The version is TLSv1.3  
The certificate verified and the result is `OK`  
And the name sent in `-servername` matched the one in the certificate  

What it does not prove  
It does not prove the request after it succeeds  
It does not prove this is the certificate a browser would see  
Verification here covers the certificate, not the whole chain with the browser's trust store  

## What breaks it

`Verification: OK` turns into an error in three cases  
First, if the machine's clock is wrong  
A certificate has a start and an end and a clock behind or ahead refuses the connection  

Second, if the name does not match  
Connecting to an IP while the certificate holds a domain name fails verification  

Third, if a certificate in the middle is missing on the machine  
The chain must reach a trusted root and yours may be incomplete  

## Exercise

Connect to the same address once without a name and once with the name  
Compare the result  
And say whether the problem was the certificate or the name you sent  

<details>
<summary>Answer</summary>

```
echo | timeout 10 openssl s_client -connect 104.20.23.154:443 -brief 2>&1 | head -3
echo | timeout 10 openssl s_client -connect 104.20.23.154:443 -servername example.com -brief 2>&1 | head -3
```

Real output  

```
80DB5E43A97F0000:error:0A000410:SSL routines:ssl3_read_bytes:sslv3 alert handshake failure:../ssl/record/rec_layer_s3.c:1593:SSL alert number 40
CONNECTION ESTABLISHED
Protocol version: TLSv1.3
Ciphersuite: TLS_AES_256_GCM_SHA384
```

Without `-servername` the handshake failed with the server's `alert number 40`  
With the name the handshake succeeded and the certificate verified `OK`  

So the certificate was never the problem  
The problem is that the server does not know which certificate to send  
And the name in `-servername` is what tells it  

</details>
