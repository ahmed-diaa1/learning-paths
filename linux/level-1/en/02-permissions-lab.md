# Chapter 2 lab: who is allowed to open this file

Chapter: [02-permissions.md](02-permissions.md)  

The lab for chapter two alone  
It does not need the chapters after it  
Expected time is fifteen minutes  

## What you will do

Write one file and move it through three permission sets  
Read the octal number and the letters side by side  
Then close a directory completely and watch the refusal  

## What you need

Linux with `chmod`, `stat`, `umask`, `mkdir`, `touch`  
Nothing that needs root  

## Steps

1 Make the work directory and one file

```
mkdir -p /tmp/lab/perm
cd /tmp/lab/perm
printf 'x\n' > note.txt
```

2 Set it to the owner only and read it back

```
chmod 600 note.txt
stat -c '%a %A %n' note.txt
```

3 Open it to everyone for reading

```
chmod 644 note.txt
stat -c '%a %A %n' note.txt
```

4 Close a directory on yourself

```
mkdir secret
chmod 700 secret
stat -c '%a %A %n' secret
chmod 000 secret
ls secret
echo "exit=$?"
chmod 700 secret
```

5 Read the mask that decides what a new file starts as

```
umask
touch fresh.txt
stat -c '%a %A %n' fresh.txt
```

## What success looks like

Step 2 prints `600` and `-rw-------`  
Step 3 prints `644` and `-rw-r--r--`  
Step 4 prints `700` and `drwx------`, then `ls` refuses with a permission error and the exit code is `2`  
Step 5 prints `0022` and the new file comes out `644`  

If step 5 prints a different mask, your file will come out with a different number, and that is the mask doing its job rather than a mistake  

If `ls secret` succeeds while the directory is `000`  
then you are root, and root ignores these bits, which is exactly why chapter 4 is about root  

## Mark yourself

<details>
<summary>Answer</summary>

```
cd /tmp/lab/perm && chmod 600 note.txt && stat -c '%a %A %n' note.txt && chmod 644 note.txt && stat -c '%a %A %n' note.txt
mkdir -p secret && chmod 000 secret && ls secret; echo "exit=$?"; chmod 700 secret
umask && touch fresh.txt && stat -c '%a %A %n' fresh.txt
```

Real output from the machine I ran it on

```
600 -rw------- note.txt
644 -rw-r--r-- note.txt
ls: cannot open directory 'secret': Permission denied
exit=2
0022
644 -rw-r--r-- fresh.txt
```

What it proves: the number and the letters are the same fact written twice, the execute bit on a directory is what lets you enter it, and a new file is not born private  
What differs on your machine: the mask if you changed it, and the file name  

</details>
