# Chapter 2 lab: the login decision is in a file, not in a program

Chapter: [02-pam.md](02-pam.md)  

The lab for chapter 2 alone  
Expected time is fifteen minutes  

## What you will do

List the files that describe how a service authenticates, then read the lines that decide a password check, in order  
And see that the order is the rule  

## What you need

Linux with `ls`, `grep`  
Nothing that needs root, because these files are readable by design  

## Steps

1 The service files

```
ls /etc/pam.d | head -5
```

2 The authentication lines of one service, in order

```
grep -vE '^#|^$' /etc/pam.d/common-auth | head -4
```

3 Count how many authentication lines there are

```
grep -c '^auth' /etc/pam.d/common-auth
```

## What success looks like

Step 1 prints file names, one per service that uses this system  
Step 2 prints the lines in the order they are applied, and the first field of each is the type and the second is the control  
Step 3 prints a count  

The control field is what makes the order matter: `required` continues even after a failure, `requisite` stops immediately, and `[success=1 default=ignore]` jumps  
On the machine I ran this on the first line was a `pam_unix.so` check with a jump of one on success, which means a correct password skips the line below it  
If your first line is different, your distribution ships a different policy, and reading the three fields is the same skill either way  

## Mark yourself

<details>
<summary>Answer</summary>

```
ls /etc/pam.d | head -5
grep -vE '^#|^$' /etc/pam.d/common-auth | head -3
grep -c '^auth' /etc/pam.d/common-auth
```

Real output from the machine I ran it on

```
chfn
chpasswd
chsh
common-account
common-auth
auth	[success=1 default=ignore]	pam_unix.so nullok
auth	requisite			pam_deny.so
auth	required			pam_permit.so
4
```

What it proves: the login decision is a list of modules applied in order, the control field decides what happens on success and failure, and the policy is data you can read  
What differs on your machine: the module list and the controls your distribution chose  

</details>
