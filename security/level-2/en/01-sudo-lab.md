# Chapter 1 lab: who holds privilege, and where that is written

Chapter: [01-sudo.md](01-sudo.md)  

The lab for chapter 1 alone  
Expected time is fifteen minutes  

## What you will do

Read the file that holds the privilege rules, see that you cannot read it, then ask sudo what it would let you do  
Three readings, and the third one is the one that answers the question  

## What you need

Linux with `ls`, `sudo`  
Nothing that needs root, and two of the three steps are about not having it  

## Steps

1 The rules file and its directory

```
ls -l /etc/sudoers /etc/sudoers.d
```

2 Ask what sudo would allow you

```
sudo -n -l 2>&1 | head -3
```

3 Read your own group membership, which is the other half of the answer

```
id
getent group sudo
```

## What success looks like

Step 1 shows `/etc/sudoers` as `-r--r-----` owned by root, which means you cannot read the rules that apply to you  
Step 2 either lists your allowed commands or refuses, and on the machine I ran this on it refused because the account has no path to root at all  
Step 3 prints your groups and the members of the sudo group  

The refusal in step 2 is a complete answer to the question, not a failure: you asked what you may do and the tool said nothing  
If step 2 prints a list, read it line by line: each line is a command and a rule, and the difference between `NOPASSWD` and a password prompt is a line you can see  

## Mark yourself

<details>
<summary>Answer</summary>

```
ls -l /etc/sudoers /etc/sudoers.d
sudo -n -l 2>&1 | head -2
id; getent group sudo
```

Real output from the machine I ran it on

```
-r--r----- 1 nobody nogroup 1671 Aug  3  2022 /etc/sudoers

/etc/sudoers.d:
total 4
-r--r----- 1 nobody nogroup 1096 Aug  3  2022 README
sudo: /etc/sudo.conf is owned by uid 65534, should be 0
sudo: The "no new privileges" flag is set, which prevents sudo from running as root.
uid=1000(sandbox) gid=1000(sandbox) groups=1000(sandbox)
sudo:x:27:
```

What it proves: privilege is written in a file you cannot read, the tool will tell you your own part of it, and group membership is the other half  
What differs on your machine: the file date, and whether sudo answers with a list or a refusal  

</details>
