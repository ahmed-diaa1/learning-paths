# Chapter 5 lab: the program is installed and the command is still not found

Chapter: [05-packages.md](05-packages.md)  

The lab for chapter five alone  
It does not need the chapters after it  
Expected time is fifteen minutes  

## What you will do

Ask where one command really comes from and which package owns it  
Then write your own program and watch the shell refuse to run it until its directory is in the list the shell searches  

## What you need

Linux with `type`, `dpkg` or `rpm`, `chmod`, `printf`  
Nothing that needs root  

## Steps

1 Ask where `ls` comes from, and whether there is more than one

```
type -a ls | head -2
```

2 Ask which package owns it

```
dpkg -S /bin/ls
```

3 Write a program of your own in a directory of your own

```
mkdir -p /tmp/lab/mybin
printf '#!/bin/sh\necho hi from mytool\n' > /tmp/lab/mybin/mytool
chmod +x /tmp/lab/mybin/mytool
```

4 Call it by name before its directory is in the path

```
mytool
echo "exit=$?"
```

5 Call it with the directory added to the path for this command only

```
PATH="$PATH:/tmp/lab/mybin" mytool
```

6 Ask which package owns a file no package installed

```
dpkg -S /tmp/lab/mybin/mytool
echo "exit=$?"
```

## What success looks like

Step 1 prints two lines, and on most systems they name the same file through two paths, one of them under `/usr/bin`  
Step 2 names the package, which on Debian and Ubuntu is `coreutils`  
Step 4 fails, the shell prints its own line saying the command was not found, and the exit code is `127`  
Step 5 prints `hi from mytool`  
Step 6 prints a line saying no path matched, and the exit code is `1`  

The wording of the not-found line differs between bash and zsh, so what has to match is the exit code `127` and the fact that the program did not run  
If step 4 prints `hi from mytool`, that directory was already in your path  

## Mark yourself

<details>
<summary>Answer</summary>

```
type -a ls | head -2; dpkg -S /bin/ls
mytool; echo "exit=$?"
PATH="$PATH:/tmp/lab/mybin" mytool
dpkg -S /tmp/lab/mybin/mytool; echo "exit=$?"
```

Real output from the machine I ran it on

This output depends on the machine it was recorded on: the numbers, the sizes and the timing change from one host to the next

```
ls is /usr/bin/ls
ls is /bin/ls
coreutils: /bin/ls
bash: line 14: mytool: command not found
exit=127
hi from mytool
dpkg-query: no path found matching pattern /tmp/lab/mybin/mytool
exit=1
```

What it proves: a command is a file found through a list of directories, the package manager can say who put that file there, and your own programs are found the same way  
What differs on your machine: the package name if you are not on Debian or Ubuntu, and the wording of the not-found line  

</details>
