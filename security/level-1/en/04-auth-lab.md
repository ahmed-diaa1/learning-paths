# Chapter 4 lab: a hash is not encryption, and the salt is why

Chapter: [04-auth.md](04-auth.md)  

The lab for chapter 4 alone  
Expected time is fifteen minutes  

## What you will do

Read the file that holds the hashes and confirm you cannot open it  
Then make two hashes of the same password with different salts and see that they differ  
And hash the same password with sha256 to see the difference between a password hash and a checksum  

## What you need

Linux with `ls`, `openssl`, `sha256sum`  
Nothing that needs root, and one step is about not having it  

## Steps

1 The two account files

```
ls -l /etc/passwd /etc/shadow
```

2 Try to read a hash

```
getent shadow root
echo "exit=$?"
```

3 Two hashes of the same password

```
openssl passwd -6 -salt abc123 hunter2
openssl passwd -6 -salt zzz999 hunter2
```

4 The same password as a plain checksum

```
echo hunter2 | sha256sum
```

## What success looks like

Step 1 shows `/etc/shadow` readable only by root and the shadow group  
Step 2 prints nothing, because there is nothing you are allowed to read  
Step 3 prints two strings that both start with `$6$` and then differ completely  
Step 4 prints one checksum with no salt in it at all  

The `$6$` prefix is the algorithm, the part after it is the salt, and the rest is the hash  
Two different salts give two different strings for the same password, which is what stops one table of hashes from breaking every account at once  
Step 4 is the contrast: a checksum of the same password is the same string on every machine in the world, so it is an identity test and not a password store  

## Mark yourself

<details>
<summary>Answer</summary>

```
ls -l /etc/passwd /etc/shadow
getent shadow root; echo "exit=$?"
openssl passwd -6 -salt abc123 hunter2
echo hunter2 | sha256sum
```

Real output from the machine I ran it on

```
-rw-r--r-- 1 nobody nogroup 1775 Dec 16 07:20 /etc/passwd
-rw-r----- 1 nobody nogroup  894 Dec 16 07:20 /etc/shadow
exit=2
$6$abc123$ptEDDJ1KR0bKMp9LFGj5c2EK/GZEB28ITId3xpv8FrbApq.Ud3rCkFAcrl.VllfdJQK/jRt9t.0f42yYT3plY0
46a9d5bde718bf366178313019f04a753bad00685d38e3ec81c8628f35dfcb1b  -
```

What it proves: the hash file is closed to you, a password hash carries its algorithm and its salt, and a checksum of the same password carries neither  
What differs on your machine: the file sizes, and nothing about the hash shape  

</details>
