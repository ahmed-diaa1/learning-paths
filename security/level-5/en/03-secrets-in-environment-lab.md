# Chapter 3 lab: a secret in the environment, and who can read it

Chapter: [03-secrets-in-environment.md](03-secrets-in-environment.md)  

The lab for chapter 3 alone  
Expected time is fifteen minutes  

## What you will do

Put a secret in one process's environment and read it back from `proc`  
Then see the difference between a variable you set for a command and one you set in your own shell  
And read who is allowed to see that file  

## What you need

Linux with `sh`, `tr`, `grep`, `ls`  
Nothing that needs root  

## Steps

1 A secret in one process

```
MY_TOKEN=abc123 sh -c 'tr "\0" "\n" < /proc/$$/environ | grep MY_TOKEN'
```

2 The same variable set for a command only

```
sh -c 'MY_SECRET=xyz tr "\0" "\n" < /proc/$$/environ | grep -c MY_SECRET'
```

3 Who can read a process environment

```
ls -l /proc/self/environ
```

## What success looks like

Step 1 prints `MY_TOKEN=abc123`, because the variable was in that shell's environment and `proc` shows it  
Step 2 prints `0`, because the variable was set for the `tr` command and not for the shell that read its own environment  
Step 3 prints the file with mode `0400` or `-r--------` and owned by you  

The two results are the chapter: where you put a variable decides who can read it, and `proc` gives it to anyone who may read your process  
The mode in step 3 is why another user cannot read your environment on a normal machine, and why the same trick works for a process running as the same user  
If step 1 prints nothing, your shell is not passing the variable down, which is worth knowing before you put a secret there  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: volatile -->

```
MY_TOKEN=abc123 sh -c 'tr "\0" "\n" < /proc/$$/environ | grep MY_TOKEN'
sh -c 'MY_SECRET=xyz tr "\0" "\n" < /proc/$$/environ | grep -c MY_SECRET'
ls -l /proc/self/environ
```

Real output from the machine I ran it on

This output depends on the machine it was recorded on: the numbers, the sizes and the timing change from one host to the next

```
MY_TOKEN=abc123
0
-r-------- 1 sandbox sandbox 0 Dec 20 22:06 /proc/self/environ
```

What it proves: the environment is a file any process of yours can read, a variable set for one command lives only there, and the file's mode is the only boundary  
What differs on your machine: nothing about the shape, and the mode if your kernel differs  

</details>
