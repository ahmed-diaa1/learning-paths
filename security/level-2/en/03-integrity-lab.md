# Chapter 3 lab: fingerprints you keep, and one file you change

Chapter: [03-integrity.md](03-integrity.md)  

The lab for chapter 3 alone  
Expected time is fifteen minutes  

## What you will do

Take fingerprints of two files and keep them in a list  
Change one file  
Then let the machine compare the list against the files and name what changed  

## What you need

Linux with `sha256sum`  
Nothing that needs root  

## Steps

1 Take the fingerprints

```
mkdir -p /tmp/lab/integrity && cd /tmp/lab/integrity
echo one > a.txt && echo two > b.txt
sha256sum a.txt b.txt > manifest.txt
cat manifest.txt
```

2 Change one file, leave the other alone

```
echo tampered > a.txt
```

3 Compare the list against the files

```
sha256sum -c manifest.txt
echo "exit=$?"
```

## What success looks like

Step 1 prints two lines, each a hash and a file name  
Step 3 prints `a.txt: FAILED` and `b.txt: OK`, then a warning that one checksum did not match, and exits with `1`  

The list is the part that makes this useful: the hashes were taken before the change, and the comparison is a single command that names the file  
If you change `b.txt` instead, the names swap and everything else stays the same, which is how you know the check is reading the list and not guessing  

## Mark yourself

<details>
<summary>Answer</summary>

```
cd /tmp/lab/integrity && sha256sum a.txt b.txt > manifest.txt && cat manifest.txt
echo tampered > a.txt
sha256sum -c manifest.txt; echo "exit=$?"
```

Real output from the machine I ran it on

```
2c8b08da5ce60398e1f19af0e5dccc744df274b826abe585eaba68c525434806  a.txt
27dd8ed44a83ff94d557f9fd0412ed5a8cbca69ea04922d88c01184a07300a5a  b.txt
a.txt: FAILED
b.txt: OK
sha256sum: WARNING: 1 computed checksum did NOT match
exit=1
```

What it proves: a fingerprint taken before a change is a claim you can test later, the check names the file, and the exit code carries the answer for a script  
What differs on your machine: the hashes, and nothing else  

</details>
