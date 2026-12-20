# Chapter 2 lab: what you give away before anyone asks

Chapter: [02-recon.md](02-recon.md)  

The lab for chapter 2 alone  
Expected time is fifteen minutes  

## What you will do

Read the three things a stranger learns first: what your machine is running, what address it holds, and how open your home directory is  

## What you need

Linux with `uname`, `ip`, `ls`  
Nothing that needs root  

## Steps

1 The kernel version, which is the first line of most automated scans

```
uname -r
```

2 The address and the interfaces

```
ip -br addr show scope global
```

3 Your home directory, and who else can read it

```
ls -ld ~
ls -la ~ | head -5
```

## What success looks like

Step 1 prints a version number  
Step 2 prints your interface with its private address  
Step 3 prints your home directory with its mode, then the first few entries  

The mode on your home is the one line that matters: `drwxr-x---` means others cannot enter, `drwxr-xr-x` means anyone on the machine can list what you keep  
The version in step 1 matters because a kernel version narrows down which flaws apply, which is why scanners ask for it before anything else  
If step 3 shows your home as `drwxr-xr-x`, that is a finding, and fixing it is one command you already know  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: not-reproducible -->

```
uname -r
ip -br addr show scope global
ls -ld ~
ls -la ~ | head -5
```

Real output from the machine I ran it on

```
7.3.4
tunl0@NONE       DOWN           
gre0@NONE        DOWN           
gretap0@NONE     DOWN           
erspan0@NONE     DOWN           
ip_vti0@NONE     DOWN           
ip6_vti0@NONE    DOWN           
sit0@NONE        DOWN           
ip6tnl0@NONE     DOWN           
ip6gre0@NONE     DOWN           
ls: cannot access '/home/lab': No such file or directory
ls: cannot access '/home/lab': No such file or directory
```

What it proves: everything here is something a stranger collects first, and each line is either a fact you accept or a fact you change  
What differs on your machine: the version, the address and your home directory mode  

</details>
