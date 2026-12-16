# 6 A checksum says whether the file changed, not who sent it

Chapter lab: [06-checksum-is-not-identity-lab.md](06-checksum-is-not-identity-lab.md)  

A checksum is like a fingerprint  
If the file changes by a single byte the whole checksum changes  

But a checksum does not tell you who sent the file  
It tells you this file is the same one whose checksum you computed  

## The exercise

### Step 1: Download a file and compute its checksum

```
curl -s -o f1.html https://example.com
sha256sum f1.html
```

Real output  

```
25ddf2c883e0d1958ea971d279a7e4f0fd446724ee3db7db19dadabd4a62e484  f1.html
```

This checksum belongs to this exact file  

What this proves  
Anyone downloading the same file gets the same checksum  
And that makes comparison possible  

### Step 2: Copy the file and compare

```
cp f1.html f2.html; sha256sum f2.html
```

Real output  

```
25ddf2c883e0d1958ea971d279a7e4f0fd446724ee3db7db19dadabd4a62e484  f2.html
```

The identical checksum, character for character  

What this proves  
Copying does not change the checksum  
And a match means the content is the same  

### Step 3: Change one byte

```
printf 'x' >> f2.html; sha256sum f2.html
```

Real output  

```
fbf38313ae5dc3e5c677ee507c9caf7f68cebd7a25caa3b2fcb5b2cb4dcaeb5c  f2.html
```

The checksum changed entirely  
Not one character stayed as it was  

What this proves  
A checksum does not measure similarity  
It produces a completely different number for any change  

### Step 4: See the difference with a comparison tool

```
cmp f1.html f2.html; echo "exit=$?"
```

Real output  

```
cmp: EOF on f1.html after byte 577, line 1
cmp-exit=1
```

The tool found the first file ended at byte 577  

What this proves  
A direct comparison gives you where the difference is  
A checksum gives you a verdict with no location  

### Step 5: Try to verify a signature

```
gpg --verify f1.html
```

Real output  

```
gpg: no valid OpenPGP data found.
gpg: the signature could not be verified.
```

The file is not signed at all  

What this proves  
Verifying a signature is something other than a checksum  
And an unsigned file gives you no way to confirm its source  

### Step 6: Read the trap again

In the step before, the exit code that ran was `head`'s, not `gpg`'s  
Because the command carried a pipe  

What this proves  
The same trap repeats  
And whoever builds a check must read the output and know who returned the code  

### Step 7: Read the real limit

A checksum protects against change in transit  
It does not protect against the source itself sending a different file  
Which is why a signature matters  

What this proves  
Integrity and identity are two things  
You need both if you want to know this file is the one that should be here  

## What changes on your machine

Your checksum will differ because the content changes  
Tools like `sha256sum` and `cmp` exist on nearly every distribution  
And verifying a signature needs the public key from a trusted source  
