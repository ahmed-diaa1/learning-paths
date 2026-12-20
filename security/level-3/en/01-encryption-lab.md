# Chapter 1 lab: lock a file, open it, and read what a wrong password says

Chapter: [01-encryption.md](01-encryption.md)  

The lab for chapter 1 alone  
Expected time is fifteen minutes  

## What you will do

Encrypt one small file with a password, look at what came out, decrypt it back, then try a wrong password and read the failure  

## What you need

Linux with `openssl`  
Nothing that needs root  

## Steps

1 Write a file and lock it

```
mkdir -p /tmp/lab/crypto && cd /tmp/lab/crypto
echo 'secret line' > plain.txt
openssl enc -aes-256-cbc -pbkdf2 -salt -in plain.txt -out enc.bin -pass pass:hunter2
ls -l plain.txt enc.bin
```

2 Open it with the right password

```
openssl enc -d -aes-256-cbc -pbkdf2 -in enc.bin -pass pass:hunter2
```

3 Open it with the wrong one

```
openssl enc -d -aes-256-cbc -pbkdf2 -in enc.bin -pass pass:wrong 2>&1 | head -2
```

## What success looks like

Step 1 prints nothing and leaves a file of 32 bytes for a 12 byte input, because the salt and the padding are added  
Step 2 prints `secret line`  
Step 3 prints `bad decrypt` and an error line naming the padding check  

The failure in step 3 is the whole lesson: there is no password prompt and no "wrong password", there is a decryption that produced bytes that are not valid padding  
That means a wrong password is detected by a check on the result, not by a check on the password, and the same is true of every system that does this  
If step 3 prints something instead of failing, your `openssl` is old enough to skip the check and the file would silently decrypt to garbage  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: volatile -->

```
openssl enc -aes-256-cbc -pbkdf2 -salt -in plain.txt -out enc.bin -pass pass:hunter2
openssl enc -d -aes-256-cbc -pbkdf2 -in enc.bin -pass pass:hunter2
openssl enc -d -aes-256-cbc -pbkdf2 -in enc.bin -pass pass:wrong 2>&1 | head -2
```

Real output from the machine I ran it on

This output depends on the machine it was recorded on: the numbers, the sizes and the timing change from one host to the next

```
secret line
bad decrypt
808BD03A8B7F0000:error:1C800064:Provider routines:ossl_cipher_unpadblock:bad decrypt:../providers/implementations/ciphers/ciphercommon_block.c:124:
```

What it proves: the cipher text is longer than the plain text by design, the right password gives back the same bytes, and the wrong one is caught by a padding check rather than by knowing the password  
What differs on your machine: the size of the encrypted file and the wording of the error  

</details>
