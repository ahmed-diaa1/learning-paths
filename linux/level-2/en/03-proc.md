# 3 A process using resources and its details unknown

Chapter lab: [03-proc-lab.md](03-proc-lab.md)  

## The situation

A process shows in the list and the number beside it says nothing  
And the question is where its details are before deciding to kill it or not  

## The command and its output

```
ls /proc/self | head -5; cat /proc/self/stat | cut -d' ' -f1-5
```

Real output  

```
arch_status
attr
autogroup
auxv
cgroup
1533 (cat) R 1520 1519
```

## What it proves and what it does not

What it proves  
Every process has a directory holding files  
And the first five fields of `stat` are the number, the name, the state, and the parent and group numbers  

State `R` means running  
And `1520` and `1519` are the process that started it and its group  

What it does not prove  
It does not prove the process is harmful  
And it does not prove it consumes much  
This file is a description, not a verdict  

## What breaks it

`/proc` is not a disk  
It is a view of kernel state  
And when the process closes the directory vanishes and there is nothing left to read  

And the case where the command lies  
If the process became a zombie  
it stays in the list with state `Z` and holds no executable files  
And whoever assumes every listed process is running is wrong  

## Exercise

Read the state of a running process  
Compare the state field with the memory field  
And say whether the state alone is enough for a verdict  

<details>
<summary>Answer</summary>

```
cat /proc/self/stat | cut -d" " -f3; grep VmRSS /proc/self/status
```

Real output  

```
R
VmRSS:	    1932 kB
```

State `R` and memory 1932 kilobytes, and that figure changes every time you run the command  

The state alone is not enough  
`R` means running at this instant and says nothing about consumption or duration  
And whoever reads only the state sees an incomplete picture  

</details>
