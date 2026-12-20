# Chapter 9 lab: the three numbers every process starts with

Chapter: [09-file-descriptors.md](09-file-descriptors.md)  

The lab for chapter nine alone  
Expected time is ten minutes  

## What you will do

Look at the numbers a process holds before you do anything  
Open a fourth one yourself and see it appear  
Then read the limit that decides how many you can have  

## What you need

Linux with `sh`, `ls`, `ulimit`  
Nothing that needs root  

## Steps

1 Look at the descriptors of a process that does nothing

```
sh -c 'ls -l /proc/self/fd'
```

2 Open a file on number three and look again

```
sh -c 'exec 3> /tmp/lab/out.txt; ls -l /proc/self/fd'
```

3 Read the soft and the hard limit

```
ulimit -n
ulimit -Hn
```

## What success looks like

Step 1 prints three lines numbered 0, 1 and 2, and a fourth line for the `ls` reading the directory itself  
Step 2 prints those plus number 3 pointing at `/tmp/lab/out.txt`  
Step 3 prints two numbers, the soft limit first and the hard limit second  

If step 3 prints `unlimited` for the hard limit, the kernel is not counting you, and that is a fact worth knowing about your machine  
If step 2 prints no number 3, the `exec` failed, and the usual cause is a directory that does not exist  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: not-reproducible -->

<!-- labcheck: needs /tmp/lab -->

This output depends on state an earlier chapter created, and the steps above assume it is there

```
sh -c 'exec 3> /tmp/lab/out.txt; ls -l /proc/self/fd'
ulimit -n; ulimit -Hn
```

Real output from the machine I ran it on

This output depends on state an earlier chapter created, and the steps above assume it is there

```
total 0
lr-x------ 1 sandbox sandbox 64 Dec 20 22:09 0 -> pipe:[283814]
l-wx------ 1 sandbox sandbox 64 Dec 20 22:09 1 -> pipe:[283815]
l-wx------ 1 sandbox sandbox 64 Dec 20 22:09 2 -> pipe:[283815]
l-wx------ 1 sandbox sandbox 64 Dec 20 22:09 3 -> /tmp/lab/out.txt
lr-x------ 1 sandbox sandbox 64 Dec 20 22:09 4 -> /proc/9/fd
1024
4096
```

What it proves: 0, 1 and 2 are given to you at birth, `exec` opens a file on a number you choose, and the limit is two numbers because one can be raised and one cannot  
What differs on your machine: the pipe numbers and the two limits  

</details>
