# 1 A command that works on your machine and not on your colleague's

Chapter lab: [01-terminal-lab.md](01-terminal-lab.md)  

## The situation

A colleague sends you a command and says it works on theirs  
You run it and get file not found  
The difference is not the command  
It is where you are standing  

## The command and its output

```
pwd; ls -la / | head -4
```

Real output  

```
/tmp
total 1048
drwxr-xr-x  22 root    root      4096 Dec 15 15:41 .
drwxr-xr-x  22 root    root      4096 Dec 15 15:41 ..
drwxr-xr-x   5 root    root      4096 Dec 14 14:42 __modal
```

## What it proves and what it does not

What it proves  
You are in `/tmp`  
The second command reads from the root, not from where you stand  
And `ls -la` shows hidden entries too  

What it does not prove  
It does not prove the file you want is absent from the machine  
It is only absent from where you are  

A path starting with a slash is absolute  
One that does not is relative and is computed from where you stand  

## What breaks it

`ls` lies in one well known case  
If a file's name starts with a dot the plain command does not show it  
So you conclude it is missing while it is there  
The fix is `-a`, as above  

And the second case  
If your directory sits behind a symlink  
`pwd` shows the logical path, not the real one  
For the real one use `pwd -P`  

## Exercise

Go to any directory and run two commands  
One with a relative path and one with an absolute path  
And say why both reach the same file  

<details>
<summary>Answer</summary>

```
cd /etc && ls passwd && ls /etc/passwd && pwd
```

Real output  

```
passwd
/etc/passwd
/etc
```

The first is relative because the name does not start with a slash  
It is computed from where you are, which is `/etc`, so it becomes `/etc/passwd`  
The second is absolute and ignores where you stand  
Both reach the same file because the relative one is converted to an absolute one from your position  

</details>
