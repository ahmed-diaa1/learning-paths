# 3 The secrets that sit in the environment

Chapter lab: [03-secrets-in-environment-lab.md](03-secrets-in-environment-lab.md)  

Any key you place in an environment variable is readable by everything inside that process  
And it sits in a file on disk for as long as the process runs  

The question is not whether that is wrong  
The question is who can read that file  

This chapter reads what you can see and what someone else can see  

## The exercise

### Step 1: Count your environment variables

```
env | wc -l
```

Real output  

```
38
```

Thirty-eight variables in this process  

What this proves  
The environment is a large container  
And everything inside it is inherited by every process started from here  

### Step 2: Search for anything that looks like a secret

```
env | grep -ciE "key|token|secret|pass"
```

Real output  

```
0
```

Not one variable whose name carries any of those words  
On this process, at this moment  

What this proves  
The search finds quickly  
And absence here means this environment is clean, not that the machine is  

### Step 3: Look at the environment file's permissions

```
ls -l /proc/self/environ
```

Real output  

```
-r-------- 1 sandbox sandbox 0 Dec 15 11:06 /proc/self/environ
```

`400` means the process owner alone may read it  
The size shows zero because it is not an ordinary file measured in bytes  

What this proves  
The environment is not open to everyone on the machine  
That protection comes from the kernel, not from the program  

### Step 4: Try to read another process's environment

```
head -c 80 /proc/1/environ
```

Real output  

```
head: cannot open '/proc/1/environ' for reading: Permission denied
```

Process one belongs to root  
And the read was refused  

What this proves  
The separation between users holds  
Whoever reads another process's environment must be that same user, or root  

### Step 5: Compare with the command line

```
tr "\0" " " < /proc/1/cmdline
```

Real output  

```
/__modal/runch-agent runch.memory_bursting
```

The command line is readable  
The environment is not  

What this proves  
The kernel separates two things  
What was said on the command line is one thing, what was placed in the environment is another with stronger protection  

### Step 6: Read your own environment in full

```
python3 -c "
d=open('/proc/self/environ','rb').read().split(b'\0')
print('vars in environ:', len([x for x in d if x]))
print('first var name:', d[0].split(b'=')[0].decode())
"
```

Real output  

```
vars in environ: 38
first var name: MODAL_IMAGE_ID
```

The same count `env` reported  
And the first name is visible  

What this proves  
A process can read its whole environment  
So anyone placing a secret in a variable must know that any code inside that process will see it  

### Step 7: Check whether a command history exists

```
ls -l ~/.bash_history
```

Real output  

```
ls: cannot access '/home/sandbox/.bash_history': No such file or directory
```

No history file  

What this proves  
A history file is written when the shell runs interactively  
And its absence makes an investigation harder, not easier  

## What changes on your machine

Your variable count will be larger on a machine with a desktop  
Your `/proc/*/environ` permissions are the same unless the system is configured otherwise  
And some systems close `/proc` reading to other users entirely  

The rule to take away  
A secret in an environment variable is readable by every line of code inside that process  
The real protection is not putting it there in the first place  
