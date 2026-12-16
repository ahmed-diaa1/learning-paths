# 1 The TLS handshake, step by step

Chapter lab: [01-tls-handshake-lab.md](01-tls-handshake-lab.md)  

The second level showed you that the certificate gets verified and that encryption starts. Here we go inside the handshake itself: the version both sides agree, the cipher, and the exchange that builds the key.  

And the value is practical. When a site fails with an old browser or with a specific tool, the cause is always one line of the handshake.  

## What both sides agree

First the version. TLS 1.2 and TLS 1.3 differ in the number of messages and in the ciphers allowed, and 1.3 is shorter and faster because it cuts the round trips.  

Second the cipher, which is a combination of three things: the key exchange algorithm, the encryption algorithm, and the integrity check.  

Third the site name in SNI, which is what decides which certificate the server sends.  

## The lab

### Step 1: read the handshake summary

```
echo | openssl s_client -connect example.com:443 -servername example.com -brief 2>&1 | head -10
```

`-brief` prints one line per thing instead of the full detail.  

Real output:  

```
CONNECTION ESTABLISHED
Protocol version: TLSv1.3
Ciphersuite: TLS_AES_256_GCM_SHA384
Peer certificate: CN = example.com
Hash used: SHA256
Signature type: ECDSA
Verification: OK
Server Temp Key: X25519, 253 bits
DONE
```

Read the lines: the version `TLSv1.3`, the cipher `TLS_AES_256_GCM_SHA384`, the signature `ECDSA`, and the temporary key `X25519`.  

What this proves: the handshake finished in three understandable lines, and every one of those lines can be the reason for a failure with an old client.  

What will differ on your machine: the version and the cipher, and an older server shows `TLSv1.2`.  

### Step 2: find which HTTP protocol they agreed

```
echo | openssl s_client -connect example.com:443 -servername example.com -alpn h2,http/1.1 2>&1 | grep -i 'ALPN'
```

`-alpn` sends the list of protocols you support.  

Real output:  

```
ALPN protocol: h2
```

What this proves: the agreement on the HTTP version happens inside the handshake before any request, and the server picked `h2` from the list you sent.  

A client that sends no ALPN gets HTTP/1.1 back, which is why old tools work but work slower.  

### Step 3: compare the two versions from the client side

```
curl -s --http2 -o /dev/null -w 'version=%{http_version}\n' https://example.com
curl -s --http1.1 -o /dev/null -w 'version=%{http_version}\n' https://example.com
```

Real output:  

```
version=2
version=1.1
```

What this proves: the same server answers on both versions and the client is what decides.  

And the difference matters: in HTTP/1.1 each request takes a connection or waits its turn, while in HTTP/2 several requests travel on the same connection at the same time.  

What this proves: a slow page with many images can be slow because of the version, not the server.  

### Step 4: see whether the connection is reused

```
echo | openssl s_client -connect example.com:443 -servername example.com -reconnect 2>&1 | grep -iE 'Reused|New,' | head -4
```

`-reconnect` reconnects several times on the same session.  

Real output:  

```
New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384
New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384
New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384
New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384
```

Every line says `New`, so the session was not reused.  

What this proves: session reuse is not guaranteed. Had it been reused you would see `Reused`, and the time difference between the two is what separates sites that open many connections.  

## Wrong ideas

TLS 1.3 is faster because it uses weaker encryption. It is faster because it uses fewer round trips, and the encryption is not weaker.  

A stronger cipher makes a site slower. Modern ciphers use instructions built into the CPU, and sometimes the stronger one is actually the faster one.  

## What will differ on your machine

The version, the cipher and the protocol. What stays is reading those lines first, before any diagnosis.  

## Something that makes a difference

When a site works in a browser and fails in a tool, compare `Protocol version` and `Ciphersuite` in both. The difference in one of those lines is the answer.  
