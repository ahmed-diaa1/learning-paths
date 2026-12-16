# 9 A script that runs once and goes wrong the second time

Chapter lab: [09-scripting-lab.md](09-scripting-lab.md)  

## The situation

A small script sums numbers and returns something odd when run again  
And the question is what each line of it actually does  

## The command and its output

```
bash -c 'sum=0; for i in 1 2 3; do sum=$((sum+i)); done; echo $sum'
```

Real output  

```
6
```

## What it proves and what it does not

What it proves  
The loop added 1, 2 and 3 and produced 6  
The variable was set before the loop  
And the arithmetic happened inside `$(( ))`  

What it does not prove  
It does not prove the script runs in any shell  
Some of that syntax belongs to `bash` and is absent from a simpler shell  

And the position of the variable matters  
Set inside the loop, every pass restarts from zero and the result is 3, not 6  

## What breaks it

An unset variable counts as zero  
So a script run in a different environment with a missing variable changes its result with no error at all  

And the case where the command lies  
If the input comes from a file with an empty line  
The loop passes over it, may count it as zero, and carries on  

## Exercise

Write a script summing 1 to 5 and printing the total  
Then move where the variable is set and watch the result  

<details>
<summary>Answer</summary>

```
bash -c 'sum=0; for i in 1 2 3 4 5; do sum=$((sum+i)); done; echo "total=$sum"'
bash -c 'for i in 1 2 3 4 5; do sum=0; sum=$((sum+i)); done; echo "total=$sum"'
```

Real output  

```
total=15
total=5
```

In the first the variable was set before the loop so the sum accumulated  
In the second it was set inside the loop so every pass began at zero and the result was only the last number  
And the script will not warn you, because each result is arithmetically correct for what it did  

</details>
