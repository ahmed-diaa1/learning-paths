# Chapter 1 lab: where you are standing

Chapter: [01-terminal.md](01-terminal.md)  

The lab for chapter one alone  
It does not need the chapters after it  
Expected time is ten minutes  

## What you will do

Build a directory, a link that points at it, and one hidden file  
Then ask the shell where you are and ask the system where you are  
And see that the two answers are not the same answer  

## What you need

Linux or macOS with a shell and `mkdir`, `ln`, `touch`, `ls`, `pwd`  
Nothing that needs root  

## Steps

1 Make the work directory and a link to it

```
mkdir -p /tmp/lab/real
ln -sfn /tmp/lab/real /tmp/lab/link
```

2 Step into the link and ask for your place twice

```
cd /tmp/lab/link
pwd
pwd -P
```

3 Make one hidden file and one visible file

```
cd /tmp/lab
touch .hidden visible
```

4 List the directory plainly, then with the hidden entries

```
ls
ls -a
```

## What success looks like

`pwd` prints the path you typed, the one with `link` in it  
`pwd -P` prints the real directory, the one with `real` in it  
`ls` prints the two files and the link, and `ls -a` prints those plus `.hidden` and the two dots  

If `pwd` and `pwd -P` print the same line  
then the `cd` did not put you inside the link, and the usual cause is that the link was made after you changed directory  

If `ls` shows `.hidden` without `-a`  
then your shell has an alias on `ls` that adds options; run `\ls` to reach the plain command  

## Mark yourself

<details>
<summary>Answer</summary>

```
cd /tmp/lab/link && pwd && pwd -P
cd /tmp/lab && ls && ls -a
```

Real output from the machine I ran it on

```
/tmp/lab/link
/tmp/lab/real
link
real
visible
.
..
.hidden
link
real
visible
```

What it proves: the shell keeps the path you typed and the system resolves it to the real one, and a name starting with a dot is only listed when you ask for it  
What differs on your machine: nothing except the directory you picked  

</details>
