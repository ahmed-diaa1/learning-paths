# 8 A big text file and the answer in one line

Chapter lab: [08-text-lab.md](08-text-lab.md)  

## The situation

A configuration file with thousands of lines  
And what is needed is how many accounts hold a real shell  
The question is which tool answers without opening the file by hand  

## The command and its output

```
awk -F: '$3>=1000{print $1}' /etc/passwd; grep -c bash /etc/passwd
```

Real output  

```
nobody
sandbox
2
```

## What it proves and what it does not

What it proves  
Two lines in `/etc/passwd` carry a number of a thousand or more  
And one of them is `nobody`, which is not a human account  

What it does not prove  
It does not prove these accounts log in  
`nobody` has a high number but its shell is not a login shell  

And the difference between the two tools  
`awk` understands columns and tests a condition  
`grep` looks for text anywhere in the line  

## What breaks it

`grep -c bash` counts lines containing the word  
It does not tell an account whose shell is `bash` from a line mentioning it elsewhere  
And that count reads as a reassuring number that is not the one you want  

And the case where it lies  
If the file holds duplicate lines or commented ones  
`grep` counts them all  

## Exercise

Count the accounts numbered a thousand and above  
Then count how many of them hold a real shell  
And say what the difference between the two figures is  

<details>
<summary>Answer</summary>

```
awk -F: '$3>=1000 && $7 !~ /(nologin|false)$/ {print $1}' /etc/passwd
```

Real output  

```
sandbox
```

The only account above a thousand with a real shell is `sandbox`  
And the gap from the earlier count is the condition added on the seventh field  
Which is the difference between counting lines and reading structure  

</details>
