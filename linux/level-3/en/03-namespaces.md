# 3 Isolation: containers from the inside

Chapter lab: [03-namespaces-lab.md](03-namespaces-lab.md)  

A container is not a small machine. It is an ordinary process on the same kernel that simply cannot see certain things, and those things are called **namespaces**, each isolating one kind of resource.  

## The types that matter

| Type | What it isolates |
|---|---|
| `mnt` | mount points |
| `net` | interfaces and ports |
| `pid` | process numbers |
| `user` | users and their numbers |

The ones that matter for security are `net` and `pid`, because they separate the network and the processes.  

## The lab

### Step 1: see the isolation on your machine

```
lsns | head -4
```

`lsns` lists every namespace and the processes inside it.  

Real output:  

```
        NS TYPE   NPROCS   PID USER    COMMAND
4026531832 mnt         4   815 sandbox /usr/local/bin/agent-exec-server --mode sealed-boot --port 8080
4026531833 net         4   815 sandbox /usr/local/bin/agent-exec-server --mode sealed-boot --port 8080
4026531834 time        4   815 sandbox /usr/local/bin/agent-exec-server --mode sealed-boot --port 8080
```

What this proves: this machine is itself running inside isolation, and process 815 lives in at least three namespaces.  

On an ordinary machine you would find few lines, because every process shares the same namespaces.  

### Step 2: understand the number in the first column

That number is the namespace identifier, and two processes sharing a number see the same thing.  

What this proves: isolation is not something switched on and off, it is a set of identifiers handed to processes.  

### Step 3: know that isolation is not encryption and not full protection

A container with a kernel bug affects the kernel itself, and the kernel is shared by every container.  

What this proves: a container is isolation and not total isolation, and the difference from a virtual machine is that the VM has its own kernel.  

That is the most important security point about containers, and whoever tells you a container is as safe as a VM is not being accurate.  

### Step 4: look at the tool that creates isolation

```
unshare --help 2>&1 | head -2
```

`unshare` runs a process in a new namespace.  

The tool exists on my box, and running `unshare --net` gives the new process no network at all, with `ip addr` inside showing loopback only.  

I did not run that in full because it needs privileges. On your machine you run it and watch the difference in `ip addr`.  

What this proves: isolation is one command away, and what is inside cannot see what is outside.  

## Wrong ideas

A container is a small virtual machine. It is a process on the same kernel, and the VM has its own kernel.  

A container protects against everything. It stops a process seeing certain things and does not protect against a bug in the kernel itself.  

## What will differ on your machine

The process names and the numbers. What stays is asking `lsns` first to know where you are.  

## Something that makes a difference

When someone says containers are isolated, ask isolated from what. The isolation in the network and the filesystem is real, and the isolation in the kernel does not exist.  
