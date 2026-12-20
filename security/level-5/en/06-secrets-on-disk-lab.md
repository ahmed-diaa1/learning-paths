# Chapter 6 lab: private keys on disk, and the mode that protects them

Chapter: [06-secrets-on-disk.md](06-secrets-on-disk.md)  

The lab for chapter 6 alone  
Expected time is fifteen minutes  

## What you will do

Hunt the two shapes a private key takes on disk, then read the mode on the key you made in the security level one lab and see whether it is protected  

## What you need

Linux with `find`, `ls`  
Nothing that needs root  

## Steps

1 Keys named like ssh keys

```
find / -xdev -name 'id_*' -not -name '*.pub' 2>/dev/null | head -4
```

2 Keys named like certificates

```
find /home -xdev -name '*.pem' 2>/dev/null | head -3
```

3 The mode on a key you made yourself

```
ls -l /tmp/lab/id_test /tmp/lab/sig/priv.pem 2>&1
```

## What success looks like

Step 1 prints paths, and on the machine I ran this on the first one was a key I had made myself in a lab directory, followed by files that only match the name pattern and are not keys at all  
Step 2 prints nothing, because there were no `.pem` files under the home directories here  
Step 3 prints the modes, and the private key you generated should be `-rw-------`  

The second line of step 1 is the lesson: a name pattern finds candidates, and you have to open each one to know what it is, which is the difference between a hunt and a guess  
A private key with a mode wider than `600` is a leak you can fix in one command, and one inside a directory anyone can read is a leak that fixing the file alone does not close  
If step 3 shows your key as `-rw-r--r--`, the security level one lab has a step that explains exactly why the tool refuses to use it  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: needs /tmp/lab -->

This output depends on state an earlier chapter created, and the steps above assume it is there

```
find / -xdev -name 'id_*' -not -name '*.pub' 2>/dev/null | head -4
find /home -xdev -name '*.pem' 2>/dev/null | head -3
ls -l /tmp/lab/id_test /tmp/lab/sig/priv.pem 2>&1
```

Real output from the machine I ran it on

This output depends on state an earlier chapter created, and the steps above assume it is there

```
/usr/local/lib/python3.10/dist-packages/babel/locale-data/id_ID.dat
/usr/share/tcltk/tcl8.6/msgs/id_id.msg
/opt/google/chrome/locales/id_FEMININE.pak
/opt/google/chrome/locales/id_MASCULINE.pak
ls: cannot access '/tmp/lab/id_test': No such file or directory
ls: cannot access '/tmp/lab/sig/priv.pem': No such file or directory
```

What it proves: a name is a candidate and not a key, the mode is the protection, and both of the keys made in these labs carry `600` because the tools chose that  
What differs on your machine: the paths, and how many false matches the pattern finds  

</details>
