# Chapter 1 lab: a baseline of a directory, compared later

Chapter: [01-baseline.md](01-baseline.md)  

The lab for chapter 1 alone  
Expected time is fifteen minutes  

## What you will do

Take fingerprints of every file in a directory and keep them outside it  
Change one file  
Then compare the whole directory with one command and see it name the file that moved  

## What you need

Linux with `find`, `sha256sum`, `sort`  
Nothing that needs root  

## Steps

1 Build the baseline

```
mkdir -p /tmp/lab/base/data && cd /tmp/lab/base
echo alpha > data/a.txt && echo beta > data/b.txt && echo gamma > data/c.txt
find data -type f -exec sha256sum {} + | sort -k2 > baseline.txt
cat baseline.txt
```

2 Change one file

```
echo 'alpha changed' > data/a.txt
```

3 Compare the directory against the baseline

```
sha256sum -c baseline.txt; echo "exit=$?"
```

## What success looks like

Step 1 prints three lines, each a hash and a path  
Step 3 prints `data/a.txt: FAILED`, `data/b.txt: OK`, `data/c.txt: OK`, a warning about one mismatch, and exits `1`  

The baseline lives outside the directory it describes, which is the part people get wrong: a baseline stored inside the tree it measures is changed by the same event it is meant to detect  
If you add a new file to the directory, the check will not notice it, because the baseline only knows the files it was built from; that gap is worth writing down next to the check  

## Mark yourself

<details>
<summary>Answer</summary>

```
find data -type f -exec sha256sum {} + | sort -k2 > baseline.txt
echo 'alpha changed' > data/a.txt
sha256sum -c baseline.txt; echo "exit=$?"
```

Real output from the machine I ran it on

```
2c8b08da5ce60398e1f19af0e5dccc744df274b826abe585eaba68c525434806  data/a.txt
...
data/a.txt: FAILED
data/b.txt: OK
data/c.txt: OK
sha256sum: WARNING: 1 computed checksum did NOT match
exit=1
```

What it proves: a baseline is a list plus a place to keep it, the comparison names the file, and the exit code is what a script reads  
What differs on your machine: the hashes, and nothing about the shape  

</details>
