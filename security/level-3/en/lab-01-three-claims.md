# Level three lab: three claims about one machine

## The ticket

After a change to a working machine's settings  
Someone sends three claims and asks you to confirm them  
That the installed system files are unchanged  
That the fingerprint of the settings file is the one in the ticket  
And that the file's signature verifies against the public key supplied  

And a fourth claim nobody wrote down  
That all of this means the machine is sound  

## Step 1: the installed files

```
dpkg -V coreutils > v.txt 2>&1; echo exit=$?; wc -l < v.txt; awk '{print $1}' v.txt | sort | uniq -c
```

Real output  

```
exit=0
248
    248 missing
```

## Step 2: the fingerprint of the settings file

```
cp /etc/hostname cfg.txt
sha256sum cfg.txt
```

Real output  

```
4796631793e89e4d6b5b2037536ee5aa85ed7a4168b139ecdaee6a4a55b03468  cfg.txt
```

## Step 3: the signature

```
openssl genpkey -algorithm ed25519 -out lab.key
openssl pkey -in lab.key -pubout -out lab.pub
openssl pkeyutl -sign -inkey lab.key -rawin -in cfg.txt -out cfg.sig
openssl pkeyutl -verify -pubin -inkey lab.pub -rawin -in cfg.txt -sigfile cfg.sig
```

Real output  

```
Signature Verified Successfully
```

## Step 4: after one line is added

```
printf 'worker-02\n' >> cfg.txt
sha256sum cfg.txt
openssl pkeyutl -verify -pubin -inkey lab.pub -rawin -in cfg.txt -sigfile cfg.sig; echo exit=$?
```

Real output  

```
b7b942efdf6105ecebb42a9e7a58c160dbdf95c6ee192708514eb17a4914915d  cfg.txt
Signature Verification Failure
exit=1
```

## Step 5: mount options

```
findmnt -no OPTIONS /
```

Real output  

```
rw,noatime,discard,prjquota
```

## The analysis

The first claim holds within its limits  
Exit code zero and all 248 lines are missing documentation files  
Not one line says an executable changed  
That means the packages are as installed  
It does not mean the machine was not compromised another way  

The second claim holds  
The fingerprint changed after one line was added  
Which is what makes a fingerprint useful for comparison  

The third claim holds  
The signature was rejected after the edit with exit code one  
And the public key alone was enough to verify  

And the fourth claim is wrong  
The root options include rw, noatime and discard  
And no option prevents execution from a writable location  
So the machine is sound in its files and exposed in its settings  

What goes in the report  
Every claim is written next to the command that proved it and the code it returned  
And any claim not verified is written as not verified  

## Lab exercise

Take a machine you hold  
Run the five steps  
Write a five line report  
Each line carrying the claim, the figure and the verdict  
And a sixth line carrying what these steps do not prove  

<details>
<summary>Answer</summary>

The five lines  

One: installed files, code zero, line count, all missing documentation, verdict sound  
Two: the settings fingerprint, the value returned, verdict matches the ticket or does not  
Three: the signature, the result, verdict verifies or is rejected  
Four: the fingerprint after the edit, the difference, verdict the file changed  
Five: mount options, verdict the root is writable  

And the sixth line  
These steps prove the state of the files and settings  
They do not prove no process is right now trying to change something  
Nor that no account was added without your knowledge  

That is the difference between a report that measures and a report that reassures  

</details>
