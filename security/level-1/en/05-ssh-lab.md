# Chapter 5 lab: a key you make, and the mode that protects it

Chapter: [05-ssh.md](05-ssh.md)  

The lab for chapter 5 alone  
Expected time is fifteen minutes  

## What you will do

Make a key pair with no passphrase, read the two files and their modes, and read the fingerprint  
Then change the mode on the private key and see what the tool says about it  

## What you need

Linux with `ssh-keygen`, `ls`, `chmod`  
Nothing that needs root, and nothing here touches your real `~/.ssh`  

## Steps

1 Make a key pair in a scratch directory

```
mkdir -p /tmp/lab/ssh && cd /tmp/lab/ssh
ssh-keygen -t ed25519 -f /tmp/lab/ssh/id_test -N '' -C 'lab' 2>&1 | head -4
```

2 Read the two files and their modes

```
ls -l /tmp/lab/ssh/id_test /tmp/lab/ssh/id_test.pub
```

3 Read the fingerprint

```
ssh-keygen -l -f /tmp/lab/ssh/id_test.pub
```

4 Open the private key to everyone and see who complains

```
chmod 644 /tmp/lab/ssh/id_test
ssh-keygen -y -f /tmp/lab/ssh/id_test 2>&1 | head -2
```

## What success looks like

Step 1 prints the two paths it wrote and the fingerprint line  
Step 2 shows the private key as `-rw-------` and the public key as `-rw-r--r--`  
Step 3 prints one line with the key size, the fingerprint and the comment  
Step 4 prints a warning that the private key is accessible by others, and refuses to read it  

The refusal in step 4 is the protection working: the tool checks the mode before it will use the key  
If step 4 still prints a public key, your `ssh-keygen` is older and does not check, which is a fact worth knowing  
A key with no passphrase is fine for a lab and wrong for anything you care about, and that is the whole trade the chapter describes  

## Mark yourself

<details>
<summary>Answer</summary>

```
ssh-keygen -t ed25519 -f /tmp/lab/ssh/id_test -N '' -C 'lab' 2>&1 | head -4
ls -l /tmp/lab/ssh/id_test /tmp/lab/ssh/id_test.pub
ssh-keygen -l -f /tmp/lab/ssh/id_test.pub
```

Real output from the machine I ran it on

```
Generating public/private ed25519 key pair.
Your identification has been saved in /tmp/lab/id_test
Your public key has been saved in /tmp/lab/id_test.pub
The key fingerprint is:
-rw------- 1 sandbox sandbox 387 Dec 16 15:56 /tmp/lab/id_test
-rw-r--r-- 1 sandbox sandbox  85 Dec 16 15:56 /tmp/lab/id_test.pub
256 SHA256:hI3fbn1mN4ojnIAaIY6Jbfrwj9hpfVjOgO0jEMdI+3I lab (ED25519)
```

What it proves: the private key is the secret and its mode is the only thing between it and any other account on the machine, the public key is meant to be published, and the fingerprint is a short name for the public half  
What differs on your machine: the fingerprint and the comment  

</details>
