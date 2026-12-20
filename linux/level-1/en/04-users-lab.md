# Chapter 4 lab: who you are here, and what you cannot do

Chapter: [04-users.md](04-users.md)  

The lab for chapter four alone  
It does not need the chapters after it  
Expected time is ten minutes  

## What you will do

Read your own identity from three commands  
Find which group carries privilege on this machine  
Look at the file that holds the password hashes and see that you cannot open it  
And watch what `sudo` answers when it has no way to give you root  

## What you need

Linux with `id`, `whoami`, `groups`, `getent`, `ls`, `head`, `sudo`  
No step needs root, and one step is about not having it  

## Steps

1 Read who you are

```
id
whoami
groups
```

2 Ask which accounts sit in the group that carries privilege

```
getent group sudo
```

3 Look at the two files that hold accounts

```
ls -l /etc/passwd /etc/shadow
```

4 Try to open the hash file

```
head -1 /etc/shadow
```

5 Ask sudo for one harmless thing without a password

```
sudo -n true
echo "exit=$?"
```

## What success looks like

Step 1 prints a `uid=` line with your name in brackets, then your name alone, then your group list  
Step 2 prints one line starting with `sudo:` and a group number, and on many machines the member list after the last colon is empty, because membership can live in the sudoers file instead  
Step 3 shows `/etc/passwd` readable by everyone and `/etc/shadow` readable only by root and the shadow group  
Step 4 refuses with a permission error  
Step 5 either prompts for your password or refuses, and the exit code is not 0  

On the machine I ran this on, step 5 refuses because the account has no path to root at all, and the message names the no new privileges flag  
That message is about my machine  
On yours you will see a password prompt or a different refusal, and both answer the same question: whether sudo can give you root at all  

## Mark yourself

<details>
<summary>Answer</summary>

```
id; whoami; groups; getent group sudo; ls -l /etc/shadow; sudo -n true; echo "exit=$?"
```

Real output from the machine I ran it on

```
uid=1000(sandbox) gid=1000(sandbox) groups=1000(sandbox)
sandbox
sandbox
sudo:x:27:
-rw-r----- 1 nobody nogroup 894 Dec 16 07:20 /etc/shadow
sudo: /etc/sudo.conf is owned by uid 65534, should be 0
sudo: The "no new privileges" flag is set, which prevents sudo from running as root.
sudo: If sudo is running in a container, you may need to adjust the container configuration to disable the flag.
exit=1
```

What it proves: your identity is a number and a name, privilege is a group, the hash file is closed to you, and sudo is a program with rules rather than magic  
What differs on your machine: the name, the numbers, and what sudo says  

</details>
