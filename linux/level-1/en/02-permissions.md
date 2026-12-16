# 2 A file everyone can read and a file nobody can

Chapter lab: [02-permissions-lab.md](02-permissions-lab.md)  

## The situation

A script reads a file on one machine and refuses on another  
The message says permission denied  
And the first question is who owns the file and who is allowed  

## The command and its output

```
ls -l /etc/passwd /etc/shadow; stat -c '%A %U:%G %n' /etc/shadow
```

Real output  

```
-rw-r--r-- 1 root root   1775 Dec 14 14:39 /etc/passwd
-rw-r----- 1 root shadow  894 Dec 14 14:39 /etc/shadow
-rw-r----- root:shadow /etc/shadow
```

## What it proves and what it does not

What it proves  
`passwd` is world readable  
`shadow` is readable by its owner `root` and the group `shadow` only  
And anyone outside that group cannot read it  

What it does not prove  
It does not prove which user your script runs as  
And it does not prove some higher privilege bypasses the file  

The split is three groups  
Owner, group and everyone else  
Each with read, write and execute  

## What breaks it

Permissions alone do not decide  
On a filesystem mounted with `nosuid`, or with extra access rules such as ACLs  
The verdict changes  

And the case where the command lies  
`ls -l` shows the basic permissions only  
If an ACL lets another user read the file you will not see it in that line  
The evidence needs `getfacl`  

## Exercise

Create a file at `600` and read it  
Then change it to `640` and compare  
And say who can read it in each case  

<details>
<summary>Answer</summary>

```
touch /tmp/permtest; chmod 600 /tmp/permtest; ls -l /tmp/permtest; chmod 640 /tmp/permtest; ls -l /tmp/permtest; rm -f /tmp/permtest
```

Real output  

```
-rw------- 1 sandbox sandbox 0 Dec 15 15:43 /tmp/permtest
-rw-r----- 1 sandbox sandbox 0 Dec 15 15:43 /tmp/permtest
```

At `600` the owner alone  
At `640` the owner and the group  
And everyone else cannot read it in either case  

</details>
