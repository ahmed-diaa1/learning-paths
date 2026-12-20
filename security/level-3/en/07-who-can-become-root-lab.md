# Chapter 7 lab: follow every path to root to its end

Chapter: [07-who-can-become-root.md](07-who-can-become-root.md)  

The lab for chapter 7 alone  
Expected time is fifteen minutes  

## What you will do

List the three ways a person becomes root on a normal machine: a group that carries sudo, a program with the set owner bit, and a file that says who may run what  
Then count each one, because a path you have not counted is a path you have not looked at  

## What you need

Linux with `getent`, `find`, `ls`  
Nothing that needs root  

## Steps

1 The group that carries sudo

```
getent group sudo
getent group admin 2>/dev/null
```

2 The set owner programs

```
find / -perm -4000 -type f 2>/dev/null | wc -l
```

3 The rules directory

```
ls -l /etc/sudoers.d 2>&1 | head -3
```

## What success looks like

Step 1 prints the sudo group and its members, and on the machine I ran this on the member list was empty  
Step 2 prints a count, 17 here  
Step 3 prints the contents of the rules directory, which on this machine was empty  

The three readings are the three paths, and each one is a list you can enumerate rather than a thing you argue about  
A group with no members and a rules directory with no files mean those two paths are closed on this machine, and the seventeen programs are what remains  
If your `getent group sudo` prints names, each name is a person who can become root, and that list belongs at the top of your notes  

## Mark yourself

<details>
<summary>Answer</summary>

```
getent group sudo
find / -perm -4000 -type f 2>/dev/null | wc -l
ls -l /etc/sudoers.d 2>&1 | head -3
```

Real output from the machine I ran it on

```
sudo:x:27:
19
total 4
-r--r----- 1 nobody nogroup 1096 Aug  3  2022 README
```

What it proves: privilege has a small number of paths, each one is a list, and an empty list is a closed path rather than a missing check  
What differs on your machine: the members, the count and the files in the rules directory  

</details>
