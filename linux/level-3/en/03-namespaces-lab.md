# Chapter 3 lab: the same machine seen from inside a namespace

Chapter: [03-namespaces.md](03-namespaces.md)  

The lab for chapter three alone  
Expected time is fifteen minutes  

## What you will do

Read the namespace numbers your shell lives in  
Then start a shell in new namespaces and read them again  
And look at the network interfaces it sees, which is the clearest difference from a virtual machine  

## What you need

Linux with `unshare`, `ls`, `ip`, and user namespaces enabled  
Nothing that needs root, which is the point of `-Ur`  

## Steps

1 Read your own namespaces

```
ls -l /proc/self/ns
```

2 Start a shell in a new user and network namespace and read them there

```
unshare -Urn sh -c 'ls -l /proc/self/ns; ip -br link'
```

3 Come back out and read your own again

```
ls -l /proc/self/ns | head -3
```

## What success looks like

Step 1 prints one line per namespace type, each a symlink to a number in brackets  
Step 2 prints the same list with different numbers for `net` and `user`, and an interface list that holds only the loopback and tunnels  
Step 3 prints your original numbers again, because nothing you did inside changed the outside  

The numbers are the identity of the namespace, and two processes in the same namespace show the same number for that type  
If step 2 fails with `Operation not permitted`, user namespaces are disabled on your machine, and then the same demonstration needs a container or root  

## Mark yourself

<details>
<summary>Answer</summary>

```
ls -l /proc/self/ns | head -6
unshare -Urn sh -c 'ls -l /proc/self/ns | head -4; ip -br link'
```

Real output from the machine I ran it on

```
total 0
lrwxrwxrwx 1 sandbox sandbox 0 Dec 16 10:51 cgroup -> cgroup:[4026531835]
lrwxrwxrwx 1 sandbox sandbox 0 Dec 16 10:51 ipc -> ipc:[4026531839]
lrwxrwxrwx 1 sandbox sandbox 0 Dec 16 10:51 mnt -> mnt:[4026531832]
lrwxrwxrwx 1 sandbox sandbox 0 Dec 16 10:51 net -> net:[4026531833]
lrwxrwxrwx 1 sandbox sandbox 0 Dec 16 10:51 pid -> pid:[4026531836]
total 0
lrwxrwxrwx 1 root root 0 Dec 16 10:51 cgroup -> cgroup:[4026531835]
lrwxrwxrwx 1 root root 0 Dec 16 10:51 ipc -> ipc:[4026531839]
lrwxrwxrwx 1 root root 0 Dec 16 10:51 mnt -> mnt:[4026531832]
lo               DOWN           00:00:00:00:00:00 <LOOPBACK> 
tunl0@NONE       DOWN           0.0.0.0 <NOARP> 
gre0@NONE       DOWN           0.0.0.0 <NOARP> 
gretap0@NONE    DOWN           00:00:00:00:00:00 <BROADCAST,MULTICAST> 
```

What it proves: a container is namespaces on one kernel, the numbers are the identity, and the inside can differ completely while the kernel stays the same  
What differs on your machine: the numbers, and whether user namespaces are allowed at all  

</details>
