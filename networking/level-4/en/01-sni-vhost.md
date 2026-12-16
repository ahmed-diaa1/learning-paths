# 1 One address, several names

Chapter lab: [01-sni-vhost-lab.md](01-sni-vhost-lab.md)  

One server serves many sites, and two things separate them: the name in SNI during the handshake, and the Host header once encryption has started.  

When either does not match what the server expects, the answer is a 403 or a wrong certificate.  

## The lab

### Step 1: point a name at another address yourself

```
curl -s -o /dev/null -w 'code=%{http_code}\n' --resolve example.com:443:104.20.23.154 https://example.com
```

`--resolve` tells curl that this name lives at that address without asking DNS.  

Real output:  

```
code=200
```

What this proves: the address a name resolves to is not a secret, you can control it, and you can see how the server answers.  

### Step 2: point the name at an address that is not its own

```
curl -s -o /dev/null -w 'code=%{http_code}\n' --resolve example.com:443:1.1.1.1 https://example.com
```

Real output:  

```
code=403
```

What this proves: the server that answered does not know that name, and the 403 came from a layer above TCP, so the connection itself succeeded.  

Had the name been missing from the certificate, the failure would have happened before any request.  

### Step 3: understand the order of the layers

The name in SNI travels before encryption so the server knows which certificate to send. After encryption starts comes the HTTP request with its `Host` header, and the server uses that header to choose the site. Without the header it answers with its first site or refuses.  

What this proves: there are two separate checks of the name, one during the handshake and one during the request, and anyone in security needs both.  

### Step 4: try a different Host header

```
curl -s -o /dev/null -w 'code=%{http_code}\n' -H 'Host: other.example' https://example.com
```

Real output:  

```
code=403
```

What this proves: what the server checks after encryption is the header, and you can send any value in it. The answer tells you whether the server responds to names that are not its own, and that is a real security question called **host header injection**.  

## Wrong ideas

The certificate protects you from someone pointing your name at another address. The certificate checks the name during the handshake, but DNS itself is unprotected, and whoever changes DNS points you elsewhere and you get a wrong certificate because the name does not match.  

One site per server. One server serves hundreds of sites, and names separate them, not addresses.  

## What will differ on your machine

The addresses and the status codes. What stays is that you can point the name yourself and watch the difference.  

## Something that makes a difference

When a site works for someone and gives another person a 403, look at the name sent in SNI. It may differ from the one in the link.  
