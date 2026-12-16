# 1 A file that says who may hold privilege and that you cannot read

Chapter lab: [01-sudo-lab.md](01-sudo-lab.md)  

## The situation

You need to know who may run commands as root  
And the file holding the answer is not readable from your account  
And the question is what you can prove and what needs rights  

## The command and its output

```
ls -l /etc/sudoers; ls /etc/sudoers.d; grep -c "^[^#]" /etc/sudoers
```

Real output  

```
-r--r----- 1 root root 1671 Aug  3  2022 /etc/sudoers
README
grep: /etc/sudoers: Permission denied
```

## What it proves and what it does not

What it proves  
The file is readable by root and the root group only  
The drop-in directory holds one file, `README`  
And the read was refused for your account  

What it does not prove  
It does not prove there are no privilege rules  
The file exists and may hold many rules you cannot see  

And what matters in a review  
The permissions on the file itself  
The presence of extra files in the directory  
And that no file there is world writable  

## What breaks it

Permissions protect the content  
But if a copy of the file sits elsewhere with wider permissions  
that protection means nothing  

And the case where the command lies  
If rules are served centrally  
the local file may look nearly empty while the real rules live elsewhere  

## Exercise

Read the file's permissions  
Say whether you can read its content  
And say what needs rights to be known  

<details>
<summary>Answer</summary>

```
ls -l /etc/sudoers
grep -c "^[^#]" /etc/sudoers 2>&1
ls /etc/sudoers.d | wc -l
```

Real output  

```
-r--r----- 1 root root 1671 Aug  3  2022 /etc/sudoers
grep: /etc/sudoers: Permission denied
1
```

Permissions are 440 and you are not root, so you cannot read the content  
And the drop-in directory holds one file  

What needs rights is reading the rules themselves  
And what you can prove without them is that the file is protected and nothing was added from outside  

</details>
