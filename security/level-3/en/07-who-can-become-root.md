# 7 Who can become root

Chapter lab: [07-who-can-become-root-lab.md](07-who-can-become-root-lab.md)  

High privilege does not live in one place  
It lives in every account that can reach it  

And the lists saying who can reach it are written down where you can read them  

## The exercise

### Step 1: Count the accounts

```
getent passwd | wc -l
```

Real output  

```
32
```

Thirty-two accounts  
Most of them service accounts, not people  

What this proves  
The count alone says nothing  
You have to see which accounts carry real access  

### Step 2: Look at the human accounts

```
getent passwd | awk -F: '$3>=1000 && $3<65534 {print $1, $3, $7}'
```

Real output  

```
sandbox 1000 /bin/bash
```

One account numbered a thousand and above  

What this proves  
Numbers from a thousand up belong to people  
And the rest are service accounts with lower numbers  

### Step 3: See who holds a real shell

```
awk -F: '$7 !~ /(nologin|false)$/ {print $1}' /etc/passwd | wc -l
```

Real output  

```
3
```

Only three have a shell that permits login  

What this proves  
The difference between an account existing and an account logging in  
is the shell in the last field  

### Step 4: Confirm there is one root

```
awk -F: '$3==0 {print $1}' /etc/passwd
```

Real output  

```
root
```

One name with the number zero  

What this proves  
Any other name at zero is a hidden door  
And this list is the first thing to check  

### Step 5: Read the configuration file's permissions

```
ls -l /etc/sudoers; ls /etc/sudoers.d
```

Real output  

```
-r--r----- 1 root root 1671 Aug  3  2022 /etc/sudoers
README
```

The file is readable by root and the root group only  
And the drop-in directory holds one file, `README`  

What this proves  
No rules were added from outside  
And the file itself is protected from unauthorised edits  

### Step 6: Look at the members of the privilege group

```
getent group sudo
```

Real output  

```
sudo:x:27:
```

The group exists with no members  

What this proves  
An empty group means nobody gains privilege that way  
And if a name you did not expect appears there, that is the first question  

### Step 7: Tie this to a review

A review does not hunt one flaw  
It hunts every path that reaches high privilege  

What this proves  
These lists combine  
And whoever passes one leaves a mark in another  

## What changes on your machine

Your account count will be larger on a machine with a desktop  
Your `sudo` group holds your own user name  
And some distributions use a group named `wheel` instead  
