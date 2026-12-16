# 4 The password file and who may read it

Chapter lab: [04-auth-lab.md](04-auth-lab.md)  

## The situation

A question repeats in every review  
Can anyone read the password hashes  
And the answer is not in the file  
It is in the file's permissions  

## The command and its output

```
stat -c '%a %U:%G' /etc/shadow; umask
```

Real output  

```
640 root:shadow
0022
```

## What it proves and what it does not

What it proves  
The file is 640  
Its owner is root and its group is shadow  
And the current umask is 0022  

What it does not prove  
It does not prove no unexpected user sits in the shadow group  
And it does not prove the hashes are strong  

A umask of 0022 strips write from others and execute from others  
So a new file lands readable by everyone  

## What breaks it

A file's permissions protect that file only  
If a copy of it exists elsewhere with wider permissions  
that protection means nothing  

And the case where the command lies  
If extra access rules such as ACLs grant a specific user  
`stat` will not show it  
The evidence is `getfacl`  

## Exercise

Read the file's permission in numbers  
Then look at the members of the shadow group  
And say who can actually read the file  

<details>
<summary>Answer</summary>

```
stat -c "%a %U:%G" /etc/shadow; getent group shadow
```

Real output  

```
640 root:shadow
shadow:x:42:
```

The group exists at number 42 with no visible members  
So whoever can read the file is root and the group itself, with nobody in it  
And had a name appeared in the group that would be the first question in the review  

</details>
