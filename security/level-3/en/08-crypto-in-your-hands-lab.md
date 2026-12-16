# Chapter 8 lab: fingerprint, sign, verify, and one changed byte

Chapter: [08-crypto-in-your-hands.md](08-crypto-in-your-hands.md)  

The lab for chapter 8 alone  
Expected time is twenty minutes  

## What you will do

Make a key pair, take a short fingerprint of the public half, sign a file, verify it, then change one byte and verify again  
The whole cycle on your own machine, with nothing you have to trust me for  

## What you need

Linux with `openssl`, `sha256sum`  
Nothing that needs root  

## Steps

1 A key and its fingerprint

```
mkdir -p /tmp/lab/crypto2 && cd /tmp/lab/crypto2
openssl genpkey -algorithm ed25519 -out priv.pem 2>/dev/null
openssl pkey -in priv.pem -pubout -out pub.pem
sha256sum pub.pem | cut -c1-32
```

2 Sign one file

```
echo 'agreed' > contract.txt
openssl pkeyutl -sign -inkey priv.pem -rawin -in contract.txt -out sig.bin
ls -l contract.txt sig.bin
```

3 Verify, change a byte, verify again

```
openssl pkeyutl -verify -pubin -inkey pub.pem -rawin -in contract.txt -sigfile sig.bin
echo ' ' >> contract.txt
openssl pkeyutl -verify -pubin -inkey pub.pem -rawin -in contract.txt -sigfile sig.bin; echo "exit=$?"
```

## What success looks like

Step 1 prints the first 32 characters of the hash of your public key, which is the fingerprint you would read out loud to someone  
Step 2 shows the message file and a 64 byte signature  
Step 3 prints `Signature Verified Successfully`, then `Signature Verification Failure`, then exits `1`  

The fingerprint names the key, the signature binds the key to these bytes, and verification is done with the public half only  
Appending a single space was enough to break it, which is the property that makes this worth using: there is no small change  
If you sign again after the change, verification passes, because the signature now covers the new bytes and that is the difference between a broken file and a new one  

## Mark yourself

<details>
<summary>Answer</summary>

```
openssl pkeyutl -verify -pubin -inkey pub.pem -rawin -in contract.txt -sigfile sig.bin
echo ' ' >> contract.txt
openssl pkeyutl -verify -pubin -inkey pub.pem -rawin -in contract.txt -sigfile sig.bin; echo "exit=$?"
```

Real output from the machine I ran it on

```
Signature Verified Successfully
Signature Verification Failure
exit=1
```

What it proves: a fingerprint names a key, a signature binds a key to bytes, and one byte is the whole margin  
What differs on your machine: the fingerprint and the signature bytes  

</details>
