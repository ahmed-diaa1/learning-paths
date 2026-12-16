# 9 A high privilege account nobody can account for

Chapter lab: [09-incident-lab.md](09-incident-lab.md)  

## The situation

A report says there is a strange account on the server  
And the first question is whether more than one account holds root privilege  

## The command and its output

```
awk -F: '$3==0{print $1}' /etc/passwd; getent group sudo
```

Real output  

```
root
sudo:x:27:
```

## What it proves and what it does not

What it proves  
Exactly one name sits at number zero, and it is `root`  
The `sudo` group exists with no members  

What it does not prove  
It does not prove no other road to privilege exists  
Privilege can come from a `sudoers` entry or a file carrying a high bit  

And zero is the user number, not the name  
Any name at zero is root, retroactively  

## What breaks it

This reads the local `/etc/passwd` only  
If the machine takes its users from a central service  
those users will not appear in this file  

And the second case  
An account whose name resembles a system account  
will not show in this search because its number is not zero  

## Exercise

Count the accounts at number zero  
Then look at the members of the privilege group  
And say whether anything deserves a question  

<details>
<summary>Answer</summary>

```
awk -F: '$3==0{print $1}' /etc/passwd; getent group sudo
```

Real output  

```
root
sudo:x:27:
```

One name at zero  
And the privilege group is empty  

What deserves a question is any extra name at zero  
And any unexpected name in the group  
Neither is present here  

</details>
