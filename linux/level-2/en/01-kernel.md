# 1 A machine that reports a kernel version and nothing else of the story

Chapter lab: [01-kernel-lab.md](01-kernel-lab.md)  

## The situation

A problem happens on one server and not another  
Both run the same distribution  
And the first question is the kernel version and the options it booted with  

## The command and its output

```
uname -r; dmesg | head -2
```

Real output  

```
7.3.4
[    0.000000] Linux version 7.3.4 (runch@modal.com/careers) (gcc (Ubuntu 13.3.6-6ubuntu2~24.04.1) 13.3.0, GNU ld (GNU Binutils for Ubuntu) 2.42) #b3579eb2a926 SMP PREEMPT Wed Dec  2 23:41:21 UTC 2026
[    0.000000] Command line: console=hvc0 rootfstype=ext4 root=/dev/vda rw init=/__modal/runch-agent ip=172.20.6.228::172.20.0.1:255.255.0.0:modal:eth0:off clocksource=kvm-clock
```

## What it proves and what it does not

What it proves  
The kernel is 7.3.4  
It was built with a given compiler and on a given date  
And the command line carries the address, the gateway and the interface the machine booted with  

What it does not prove  
It does not prove the running settings match the files  
Some values change at runtime while configuration files stay as written  

And `dmesg` itself may be closed  
With `dmesg_restrict` set to one the command returns permission denied  

## What breaks it

The version alone says little  
The same version can be built with different options  
And settings on the command line exist in no configuration file  

And the case where the command lies  
If the machine was upgraded and the new kernel installed without a reboot  
`uname -r` reports the old kernel because that is what runs  
While the files on disk describe the new one  

## Exercise

Read the kernel version and the command line  
And say which setting there belongs to the network and which to the filesystem  

<details>
<summary>Answer</summary>

```
uname -r
dmesg | grep "Command line" | head -1
```

Real output  

```
7.3.4
[    0.000000] Command line: console=hvc0 rootfstype=ext4 root=/dev/vda rw init=/__modal/runch-agent ip=172.20.6.228::172.20.0.1:255.255.0.0:modal:eth0:off clocksource=kvm-clock
```

The network part is `ip=`, carrying the address, gateway and mask  
The filesystem part is `root=` and `rootfstype=`  
And where startup begins is `init=`  

That line is readable configuration, not magic  
And whoever compares two machines compares these two lines before comparing versions  

</details>
