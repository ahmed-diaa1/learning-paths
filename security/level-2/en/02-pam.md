# 2 The login decision is written in files, not in the program

Chapter lab: [02-pam-lab.md](02-pam-lab.md)  

## The situation

The question after any login incident is who decides the password was right  
And the answer is not the application  
It is the authentication layer  

## The command and its output

```
ls /etc/pam.d | head -4; grep -c "pam_unix" /etc/pam.d/common-auth
```

Real output  

```
chfn
chpasswd
chsh
common-account
1
```

## What it proves and what it does not

What it proves  
Every service asking about identity has a configuration file  
A shared authentication file exists  
And at least one line uses the standard authentication module  

What it does not prove  
It does not prove every service uses the same method  
Each service has its own file and they may differ  

And what matters  
The `pam_unix` module compares the password against the hash  
And a module such as `pam_faillock` governs attempts  

## What breaks it

The line count does not tell the order  
The order decides what runs first  
And a module that refuses early prevents what follows from running  

And the case where the command lies  
If a file in `/etc/pam.d` points at shared settings  
the count you see in the shared file is not the number of services using it  

## Exercise

Count how many services have an authentication file  
And how many use the standard module  
And say what the difference means  

<details>
<summary>Answer</summary>

```
ls /etc/pam.d | wc -l
grep -l "pam_unix" /etc/pam.d/* 2>/dev/null | wc -l
```

Real output  

```
20
7
```

Twenty files in the directory  
And only seven mention the standard module  

The difference means most services point at shared settings  
And whoever counts files assumes each service has its own configuration when it does not  

</details>
