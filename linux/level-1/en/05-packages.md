# 5 A package that says it is installed while the tool is missing

Chapter lab: [05-packages-lab.md](05-packages-lab.md)  

## The situation

Someone says the tool is installed on the server  
You type its name and get command not found  
And the question is whether the package is installed or the file is absent  

## The command and its output

```
dpkg -l | wc -l; dpkg -l bash | tail -1
```

Real output  

```
1403
ii  bash           5.1-6ubuntu1.1 amd64        GNU Bourne Again SHell
```

## What it proves and what it does not

What it proves  
The package list holds 1403 lines  
Package `bash` is in state `ii`, installed and configured  
And its version is `5.1-6ubuntu1.1`  

What it does not prove  
It does not prove every file of the package is present  
And it does not prove the tool you want is not inside another package  

The two letters mean something  
The first is the install state and the second the configuration state  

## What breaks it

The list says the package is installed  
But a file can be removed or changed after install  
Proving that needs a verification command, not a list  

And the case where it lies  
A package installed from a local file rather than a repository  
`dpkg -S` will find it while `apt` cannot upgrade it  

## Exercise

Find which package owns `/bin/ls`  
Count the installed and configured packages  
And compare that with the total  

<details>
<summary>Answer</summary>

```
dpkg -S /bin/ls; dpkg -l | grep -c "^ii"; dpkg -l | wc -l
```

Real output  

```
coreutils: /bin/ls
1396
1403
```

The file belongs to `coreutils`  
1396 of 1403 are installed and configured  
The seven line gap is entries not in state `ii`  
Meaning packages removed or half installed  

</details>
