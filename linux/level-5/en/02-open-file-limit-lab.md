# Chapter 2 lab: reach the limit yourself

Chapter: [02-open-file-limit.md](02-open-file-limit.md)  

The lab for chapter two alone  
Expected time is fifteen minutes  

## What you will do

Read the soft and hard limits for open files  
Then open files in a loop until the machine refuses, and read the refusal  
And notice which number in the error message matches which limit  

## What you need

Linux with `ulimit`, `python3`  
Nothing that needs root  

## Steps

1 Read the two limits

```
ulimit -n
ulimit -Hn
```

2 Read the same two from inside a program

```
python3 -c "import resource; print(resource.getrlimit(resource.RLIMIT_NOFILE))"
```

3 Open until it refuses

```
python3 - <<'EOS'
import os
opened = []
try:
    for i in range(2000):
        opened.append(os.open("/dev/null", os.O_RDONLY))
except OSError as e:
    print("failed at", len(opened), ":", e)
EOS
```

## What success looks like

Step 1 prints two numbers, the soft one first  
Step 2 prints the same two as a pair in brackets  
Step 3 prints the count it reached and a message with `Too many open files` in it  

The count is a little under the soft limit, because your shell and the interpreter already hold three descriptors before the loop starts  
If step 3 reaches 2000 without failing, your soft limit is above that, and raising the loop count is the fix rather than a different command  

## Mark yourself

<details>
<summary>Answer</summary>

```
ulimit -n; ulimit -Hn
python3 -c "import resource; print(resource.getrlimit(resource.RLIMIT_NOFILE))"
```

Real output from the machine I ran it on

```
1024
4096
(1024, 4096)
failed at 1020 : [Errno 24] Too many open files: '/dev/null'
```

What it proves: the limit is a number the process can read before it hits it, the soft limit is the one that stops you, and the hard limit is the ceiling the soft one can be raised to  
What differs on your machine: the two numbers  

</details>
