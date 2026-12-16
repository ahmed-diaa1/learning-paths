# 5 An SSH key in a directory whose permissions are wide open

Chapter lab: [05-ssh-lab.md](05-ssh-lab.md)  

## The situation

Someone logs in to a server with a key and cannot say who else could use it  
And the first question is the permissions on the directory holding it  

## The command and its output

```
stat -c '%a %n' ~/.ssh ~/.ssh/known_hosts
```

Real output  

```
700 /home/sandbox/.ssh
644 /home/sandbox/.ssh/known_hosts
```

## What it proves and what it does not

What it proves  
The key directory is 700, so its owner alone may enter  
And the fingerprints file is 644, readable by everyone  

What it does not prove  
It does not prove a private key is present  
And it does not prove no other copy of the key exists elsewhere  

And the difference between the two files  
Fingerprints are public information  
A private key is a secret and must be 600  

## What breaks it

A 700 directory protects what sits inside it  
But if the key itself is 644 inside that directory  
the protection holds from the inside only  
And any copy of the file elsewhere breaks it  

And the case where it lies  
On a shared filesystem or in a backup  
permissions on this machine say nothing about the other copy  

## Exercise

Read the permissions of the key directory and the files inside it  
And say whether any file is wider than it should be  

<details>
<summary>Answer</summary>

```
stat -c "%a %n" ~/.ssh ~/.ssh/known_hosts 2>&1
```

Real output  

```
700 /home/sandbox/.ssh
644 /home/sandbox/.ssh/known_hosts
```

The directory is 700, which is right  
The fingerprints file is 644, acceptable because it is not a secret  
Had a private key been there it would need 600  
And the rule is that a private key is never readable by anyone but its owner  

</details>
