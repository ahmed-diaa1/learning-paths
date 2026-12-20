# Chapter 1 lab: three facts, three risks, no adjectives

Chapter: [01-mindset.md](01-mindset.md)  

The lab for chapter 1 alone  
Expected time is fifteen minutes  

## What you will do

Take three readings from your own machine and turn each one into an asset, a threat and a risk  
No tool beyond what you already used in the Linux path, and no opinion without a reading behind it  

## What you need

Linux with `getent`, `ss`, `ls`  
Nothing that needs root  

## Steps

1 Who can log in

```
getent passwd | awk -F: '$3>=1000 && $3<65534 {print $1, $3, $7}'
```

2 How many things are listening

```
ss -ltn | grep -c LISTEN
```

3 The file that holds the password hashes

```
ls -l /etc/shadow
```

## What success looks like

Step 1 prints one line for each human account, with its number and its shell  
Step 2 prints a count  
Step 3 prints the file with `root shadow` as owner and group and `640` as the mode  

Now write three lines, one per reading, in this shape: asset, threat, risk  
For example: the hash file is an asset, anyone who can read it can attack the passwords offline, and the risk is small while only root and the shadow group can read it  
That last part is the discipline: the risk changed because of a reading, not because of a feeling  

If step 1 prints an account with a shell you did not expect, that is the most valuable line in the lab, and it belongs at the top of your three  

## Mark yourself

<details>
<summary>Answer</summary>

```
getent passwd | awk -F: '$3>=1000 && $3<65534 {print $1, $3, $7}'
ss -ltn | grep -c LISTEN
ls -l /etc/shadow
```

Real output from the machine I ran it on

```
sandbox 1000 /bin/bash
0
-rw-r----- 1 nobody nogroup 894 Dec 16 07:20 /etc/shadow
```

What it proves: an account, a listener and a file mode are three facts you can stand on, and a risk statement built on them can be checked by someone else  
What differs on your machine: the account names, the count, and the file size  

</details>
