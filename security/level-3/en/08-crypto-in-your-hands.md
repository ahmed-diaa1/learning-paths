# 8 Cryptography in your hands, not on a slide

Chapter lab: [08-crypto-in-your-hands-lab.md](08-crypto-in-your-hands-lab.md)  

## The situation

A payments file moves from one system to another  
And someone asks one question  
How do I prove the file that arrived is the file that was sent, byte for byte  
Not that the number in the report is right  
That the file itself was not changed  

## The command and its output

```
openssl version
printf 'transfer 4200 egp' > msg.txt
sha256sum msg.txt
openssl dgst -sha256 msg.txt
```

Real output  

```
OpenSSL 3.0.2 15 Mar 2022 (Library: OpenSSL 3.0.2 15 Mar 2022)
cce27bdb10f8c09ab2408f9746979a386e490efe9f5d467e536b90fa8934bb45  msg.txt
SHA2-256(msg.txt)= cce27bdb10f8c09ab2408f9746979a386e490efe9f5d467e536b90fa8934bb45
```

The same fingerprint from two different tools  
The file is 17 bytes and the fingerprint is 64 characters  

## What it proves and what it does not

What it proves  
Changing one byte changes the whole fingerprint  
And both tools agree on the same calculation  

What it does not prove  
A fingerprint on its own does not prove the file is the original  
If the number you compare against arrived through the same channel as the file  
then whoever changed the file changed the number with it  

And the distinction that matters at work  
A fingerprint protects against mistakes  
A signature protects against mistakes and against deliberate change  

## The signature, in figures

```
openssl genpkey -algorithm ed25519 -out key.pem
openssl pkey -in key.pem -pubout -out pub.pem
openssl pkeyutl -sign -inkey key.pem -rawin -in msg.txt -out sig.bin
openssl pkeyutl -verify -pubin -inkey pub.pem -rawin -in msg.txt -sigfile sig.bin
```

Real output  

```
Signature Verified Successfully
```

The signature is 64 bytes  
And verification needs only the public key  

Then change one digit in the amount  

```
printf 'transfer 42000 egp' > msg2.txt
openssl pkeyutl -verify -pubin -inkey pub.pem -rawin -in msg2.txt -sigfile sig.bin; echo exit=$?
```

Real output  

```
Signature Verification Failure
exit=1
```

## What it proves and what it does not

What it proves  
The signature was rejected when the file changed  
And exit code one means failure  

What it does not prove  
It does not prove the key holder is the person who sent it  
The public key says the signature was made by the matching private key  
Who owns that key is a separate question  
And that is exactly what certificates answer  

## What breaks it

First  
If the private key is in your shell history or visible in the process list  
then your signature stops being different from an ordinary fingerprint  
Because whoever takes the key can sign in your place  

Second  
If you encrypt with a passphrase on the command line  
the passphrase is written into shell history and into the process list  
And whoever reads both reads the key  

Third  
Encryption without a signature does not prove the content was unchanged  
If the content is replaced in a particular way  
decryption can produce other content without complaining  

## The case where the command lies

`sha256sum` shows a matching fingerprint while the file has been replaced  
because whoever replaced the file replaced the published fingerprint with it  
Both numbers agree and you are reassured about the wrong thing  

And `bad decrypt` on a wrong passphrase  
is not evidence the file is intact  
It is usually a padding error at the end of the block  
So the same message appears for a sound file with a wrong passphrase and for a replaced file  

## Exercise

Take a file you hold  
Fingerprint it with `sha256sum`  
Sign it with a key of your own  
Change one byte in it  
And compare what happens in each case  
Write two lines on the difference between a fingerprint and a signature, from what you saw  

<details>
<summary>Answer</summary>

```
printf 'transfer 4200 egp' > msg.txt
sha256sum msg.txt > sum.txt
openssl genpkey -algorithm ed25519 -out key.pem
openssl pkey -in key.pem -pubout -out pub.pem
openssl pkeyutl -sign -inkey key.pem -rawin -in msg.txt -out sig.bin
printf 'transfer 4201 egp' > msg.txt
sha256sum -c sum.txt; echo exit=$?
openssl pkeyutl -verify -pubin -inkey pub.pem -rawin -in msg.txt -sigfile sig.bin; echo exit=$?
```

Real output  

```
msg.txt: FAILED
sha256sum: WARNING: 1 computed checksum did not match
exit=1
Signature Verification Failure
exit=1
```

Both failed, but the meaning differs  
The fingerprint failed because the stored number no longer matches the file  
The signature failed because the content is no longer what was signed  

And the difference in two lines  
A fingerprint protects against unintended mistakes  
A signature protects against deliberate change  
Because whoever changes the file cannot change the signature without the private key  

</details>
