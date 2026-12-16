# 6 The secrets that sit on disk

Chapter lab: [06-secrets-on-disk-lab.md](06-secrets-on-disk-lab.md)  

The keys you use to reach a server live in a directory in your home  
And the permissions on that directory are the difference between a protected key and an exposed one  

This chapter reads that directory and hunts for private keys on the machine  

## The exercise

### Step 1: Look at the key directory

```
ls -la ~/.ssh
```

Real output  

```
drwx------  2 sandbox sandbox 4096 Dec 14 22:46 .
drwxr-x--- 11 sandbox sandbox 4096 Dec 15 08:31 ..
-rw-r--r--  1 sandbox sandbox  284 Dec 14 22:46 known_hosts
```

The directory is `700`, meaning its owner alone may enter  
The file inside, `known_hosts`, is `644`, meaning world readable  

What this proves  
The permissions on the directory are what protect the keys  
Because nobody else can enter it at all  

### Step 2: Understand the difference between the two files

`known_hosts` holds fingerprints of servers you connected to  
And that is not a secret  
A server fingerprint is public information  

What this proves  
Not every file in that directory is a secret  
What gets protected is the private key, not the fingerprint  

### Step 3: Hunt for any private key on the machine

```
grep -rIl "BEGIN.*PRIVATE KEY" ~ 2>/dev/null | head -3
```

Real output  

```
/home/sandbox/go/pkg/mod/gopkg.in/ini.v1@v1.68.0/ini_test.go
/home/sandbox/go/pkg/mod/gopkg.in/ini.v1@v1.64.0/ini_test.go
/home/sandbox/go/pkg/mod/github.com/projectdiscovery/retryablehttp-go@v1.3.39/buggyhttp/cmd/server.key
```

Three files appeared  
All three inside Go libraries  
And all three are test files, not real keys  

What this proves  
The search finds patterns, not secrets  
And an investigator opens the file before calling it a leak  

### Step 4: Read the permissions on those files

Those files sit inside libraries readable by any user on the machine  
Had they been real keys that would be a leak  
Since they are test data the verdict differs  

What this proves  
A verdict on a file comes after reading its content  
Not from its name or its location  

### Step 5: See what a home directory keeps

```
ls -la ~ | head -8
```

Real output, trimmed  

```
drwxr-x--- 11 sandbox sandbox 4096 Dec 15 08:31 .
-rw-r--r--  1 sandbox sandbox  220 Jan  6  2022 .bash_logout
-rw-r--r--  1 sandbox sandbox 3771 Jan  6  2022 .bashrc
drwxr-xr-x  5 sandbox sandbox 4096 Dec 15 01:22 .cache
drwxr-xr-x  6 sandbox sandbox 4096 Dec 15 06:01 .config
```

No command history file  
And the home directory is `750`, meaning the group may enter  

What this proves  
The home directory's permission decides who sees what is inside it  
And a command history file can carry secrets nobody remembered putting there  

### Step 6: Tie this to the rule

A private key must be `600`  
The directory `700`  
And a file holding a password never goes somewhere world readable  

What this proves  
The rule is simple  
And whoever breaks it breaks it once and stays exposed for years  

### Step 7: See what I could not do

I could not search other users' home directories  
Nor files needing administrative rights  

What this proves  
The review here is bounded by one user's scope  
And the chapter states that limit instead of claiming a full machine check  

## What changes on your machine

Your `~/.ssh` may hold real keys  
Your home permissions may be `700`, which is better  
And on macOS other files get recorded automatically  
