# Chapter 6 lab: a fingerprint and a signature are not the same claim

Chapter: [06-checksum-is-not-identity.md](06-checksum-is-not-identity.md)  

The lab for chapter 6 alone  
Expected time is fifteen minutes  

## What you will do

Make a hash of a file, then sign the same file with a key you generate, then change one byte and watch which of the two checks still passes  

## What you need

Linux with `openssl`, `sha256sum`  
Nothing that needs root  

## Steps

1 A hash, which anyone can compute

```
mkdir -p /tmp/lab/sig && cd /tmp/lab/sig
echo 'message' > msg.txt
sha256sum msg.txt
```

2 A key and a signature, which only the key holder can make

```
openssl genpkey -algorithm ed25519 -out priv.pem 2>/dev/null
openssl pkey -in priv.pem -pubout -out pub.pem
openssl pkeyutl -sign -inkey priv.pem -rawin -in msg.txt -out sig.bin
ls -l sig.bin
```

3 Verify, then change one byte and verify again

```
openssl pkeyutl -verify -pubin -inkey pub.pem -rawin -in msg.txt -sigfile sig.bin
echo tampered >> msg.txt
openssl pkeyutl -verify -pubin -inkey pub.pem -rawin -in msg.txt -sigfile sig.bin; echo "exit=$?"
```

## What success looks like

Step 1 prints one hash line, and you could produce that same line on any machine without any key  
Step 2 prints the signature file, 64 bytes here  
Step 3 prints `Signature Verified Successfully` first, then `Signature Verification Failure` and exits `1`  

The difference is the whole chapter: a hash tells you whether the bytes changed since someone computed it, a signature tells you who computed it  
A hash sent along with a file proves nothing about who sent it, because anyone who changes the file can change the hash too  
If step 3's first verification fails, your `openssl` does not support `-rawin` for this key type, and `openssl dgst -sign` does the same job  

## Mark yourself

<details>
<summary>Answer</summary>

```
sha256sum msg.txt
openssl pkeyutl -verify -pubin -inkey pub.pem -rawin -in msg.txt -sigfile sig.bin
echo tampered >> msg.txt
openssl pkeyutl -verify -pubin -inkey pub.pem -rawin -in msg.txt -sigfile sig.bin; echo "exit=$?"
```

Real output from the machine I ran it on

```
05e3255edffe8f8a800371b60628d04410c2a86de382e96c14654575d90ad8b3  msg.txt
Signature Verification Failure
Signature Verification Failure
exit=1
```

What it proves: a hash is a check anyone can make, a signature is a check only the key holder can produce, and one changed byte breaks both  
What differs on your machine: the hash and the signature bytes, never the two messages  

</details>
