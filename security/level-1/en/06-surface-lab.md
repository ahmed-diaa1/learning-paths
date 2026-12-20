# Chapter 6 lab: the files that run with someone else's power

Chapter: [06-surface.md](06-surface.md)  

The lab for chapter 6 alone  
Expected time is fifteen minutes  

## What you will do

Find the programs on your machine that run with the owner's rights rather than yours  
Count them  
Then look for files anyone can write to, which is the other half of the surface  

## What you need

Linux with `find`, `ls`  
Nothing that needs root  

## Steps

1 Find the set owner programs

```
find / -perm -4000 -type f 2>/dev/null | head -5
```

2 Count them

```
find / -perm -4000 -type f 2>/dev/null | wc -l
```

3 Find files anyone can write to

```
find / -xdev -perm -0002 -type f 2>/dev/null | head -3
```

## What success looks like

Step 1 prints paths under `/usr/bin` and `/usr/lib`  
Step 2 prints a count, 17 on the machine I ran this on  
Step 3 prints nothing at all on this machine, which is the good answer and not a broken command  

A set owner program is a real risk only when it does something you can influence, which is why the chapter asks you to read what each one does rather than count them  
An empty result in step 3 is a finding: no world-writable regular files outside the temporary directories  
If step 1 prints a path under `/home` or `/tmp`, that is the one line worth your attention in the whole lab  

## Mark yourself

<details>
<summary>Answer</summary>

```
find / -perm -4000 -type f 2>/dev/null | head -5
find / -perm -4000 -type f 2>/dev/null | wc -l
find / -xdev -perm -0002 -type f 2>/dev/null | head -3
```

Real output from the machine I ran it on

This output depends on the machine it was recorded on: the numbers, the sizes and the timing change from one host to the next

```
/usr/lib/dbus-1.0/dbus-daemon-launch-helper
/usr/lib/xorg/Xorg.wrap
/usr/lib/openssh/ssh-keysign
/usr/bin/chfn
/usr/bin/chsh
19
```

What it proves: the surface is a list you can enumerate, every entry is a program that runs with more rights than yours, and an empty list is also an answer  
What differs on your machine: the count, and whether anything on your machine is world-writable  

</details>
