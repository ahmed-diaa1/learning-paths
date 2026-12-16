# 1 The machine tells you how open it is

Chapter lab: [01-read-the-hardening-lab.md](01-read-the-hardening-lab.md)  

Hardening is not a tool you install  
It is a set of decisions, each one written somewhere you can read  

Files under `/proc/sys` say how the machine is configured right now  
And there are executables holding rights above what you would expect  

This chapter reads both and tells you what each number means  

## The exercise

### Step 1: Read the kernel's decisions

```
for k in kernel.randomize_va_space kernel.dmesg_restrict kernel.kptr_restrict kernel.yama.ptrace_scope net.ipv4.ip_forward net.ipv4.conf.all.rp_filter fs.protected_symlinks kernel.perf_event_paranoid; do
  p=$(echo $k | tr . /)
  printf '%s = %s\n' "$k" "$(cat /proc/sys/$p 2>&1)"
done
```

The loop turns dots into slashes to reach the file  
And `2>&1` makes the failure message visible when a file is absent  

Real output  

```
kernel.randomize_va_space = 2
kernel.dmesg_restrict = 0
kernel.kptr_restrict = 0
kernel.yama.ptrace_scope = cat: /proc/sys/kernel/yama/ptrace_scope: No such file or directory
net.ipv4.ip_forward = 0
net.ipv4.conf.all.rp_filter = 0
fs.protected_symlinks = 0
kernel.perf_event_paranoid = 2
```

2 in `randomize_va_space` means memory addresses are fully randomised  
0 in `dmesg_restrict` means any user can read kernel messages  
0 in `kptr_restrict` means kernel function addresses are not hidden  
0 in `ip_forward` means the machine does not route packets between networks  
0 in `rp_filter` means no reverse path filtering  
0 in `protected_symlinks` means the guard against symlinks in shared directories is off  

What this proves  
Every number here is a decision  
The decision is readable without administrative rights  
And whoever can read it can tell what the machine lacks  

### Step 2: Notice what is missing

One line in that output differs from the rest  
`ptrace_scope` does not exist at all  

That file comes from the `yama` module  
If the module is not loaded the file is not there  

What this proves  
Absence is information too  
A script checking a setting has to tell a value of zero apart from a missing file  

### Step 3: Count the executables that run with higher rights

```
find / -xdev -perm -4000 -type f 2>/dev/null
```

`-xdev` stops the walk from crossing onto other filesystems  
`-perm -4000` looks for the bit that makes a file run with its owner's rights  

Real output, trimmed  

```
/usr/lib/openssh/ssh-keysign
/usr/bin/chfn
/usr/bin/chsh
/usr/bin/fusermount3
/usr/bin/gpasswd
/usr/bin/mount
/usr/bin/newgrp
/usr/bin/passwd
/usr/bin/pkexec
/usr/bin/su
/usr/bin/sudo
/usr/bin/umount
/usr/share/code/chrome-sandbox
/opt/google/chrome/chrome-sandbox
```

And the total on this machine  

```
17
```

What this proves  
Any flaw in one of these files is a road to root  
Hardening starts from this list, not from nothing  

### Step 4: Look for partial capabilities

```
getcap -r /usr/bin 2>/dev/null | head
```

Real output  

```
```

No output at all  
Meaning no file in `/usr/bin` carries a partial capability  

What this proves  
A capability is the replacement for the full bit  
With none present, that road is closed on this machine  

### Step 5: Read who may read the password hashes

```
ls -l /etc/passwd /etc/shadow
```

Real output  

```
-rw-r--r-- 1 root root   1775 Dec 14 14:39 /etc/passwd
-rw-r----- 1 root shadow  894 Dec 14 14:39 /etc/shadow
```

`passwd` is world readable, which is normal because it holds only user names  
`shadow` is readable by root and the shadow group only  

What this proves  
That split is what stops any user from reading the hashes  
If `shadow` ever becomes world readable, that is the first thing to fix  

### Step 6: Read the umask

```
umask
```

Real output  

```
0022
```

That number is subtracted from the permissions of every new file  
So a new file lands world readable and writable by its owner alone  

What this proves  
Default permissions are a decision that applies to every file this user creates  
Without anyone having to remember to set it each time  

### Step 7: Find directories anyone can write into

```
find / -xdev -type d -perm -0002 2>/dev/null
```

Real output  

```
/tmp
/var/tmp
/var/crash
/run
```

Four directories  
The first three are known and intended  
`/run` is open for writing here as well  

What this proves  
World writability is not a fault by itself  
The fault is a directory where another user can replace your files  
Which is exactly why `protected_symlinks` mattered here, and it is off on this machine  

## What changes on your machine

Your kernel values will differ by distribution  
The count of bit-set files will be larger on a machine with a full desktop  
And `/run` may be closed on yours  

Changing a value needs administrative rights  
The command is `sysctl -w` and the result lasts until the next boot  
A lasting change is written into a file under `/etc/sysctl.d`  
