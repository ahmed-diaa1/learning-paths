# Chapter 8 lab: one line that answers the question

Chapter: [08-text.md](08-text.md)  

The lab for chapter eight alone  
It does not need the chapters after it  
Expected time is twenty minutes  

## What you will do

Build a log file with a known shape, then answer four questions about it, each with one line of pipes  
And learn to read the field numbers before writing the pipeline, because that is where these commands usually go wrong  

## What you need

Linux with `awk`, `sort`, `uniq`, `cut`, `grep`, `wc`  
Nothing that needs root  

## Steps

1 Build the log, five hundred lines, same seed every time so your numbers match mine

```
mkdir -p /tmp/lab
python3 - <<'EOS'
import random
random.seed(7)
ips = ["10.0.0.5", "10.0.0.9", "192.168.1.4"]
paths = ["/index.html", "/login", "/api/v1/orders", "/static/app.js"]
codes = ["200", "200", "200", "404", "500"]
with open("/tmp/lab/access.log", "w") as f:
    for i in range(500):
        f.write(f'{random.choice(ips)} - - [{i:04d}] "GET {random.choice(paths)} HTTP/1.1" {random.choice(codes)} {random.randint(100, 9000)}\n')
EOS
```

2 Count the lines

```
wc -l < /tmp/lab/access.log
```

3 Count the hits per address, most first

```
awk '{print $1}' /tmp/lab/access.log | sort | uniq -c | sort -rn
```

4 Count the server errors, then the paths, then the bytes

```
awk '$8 == 500' /tmp/lab/access.log | wc -l
cut -d'"' -f2 /tmp/lab/access.log | awk '{print $2}' | sort | uniq -c | sort -rn
awk '{s += $9} END {print s}' /tmp/lab/access.log
```

5 Find one address and keep the line numbers

```
grep -n '10.0.0.9' /tmp/lab/access.log | head -2
```

## What success looks like

Step 2 prints `500`  
Step 3 prints three lines, each a count and an address, largest count first  
Step 4 prints `86`, then four lines of path counts, then `2224466`  
Step 5 prints two lines that begin with `1:` and `4:`  

If step 3 prints something strange, print one line of the file and count the fields with `awk '{print NF}'`: the address is field 1, the path is field 6, the code is field 8 and the bytes are field 9 in this shape, and the quotes around the request are what shift the numbers  
If step 4 prints a different byte total, your file is not the one step 1 writes; run step 1 again in an empty directory  

## Mark yourself

<details>
<summary>Answer</summary>

```
wc -l < /tmp/lab/access.log
awk '{print $1}' /tmp/lab/access.log | sort | uniq -c | sort -rn
awk '$8 == 500' /tmp/lab/access.log | wc -l
cut -d'"' -f2 /tmp/lab/access.log | awk '{print $2}' | sort | uniq -c | sort -rn
awk '{s += $9} END {print s}' /tmp/lab/access.log
grep -n '10.0.0.9' /tmp/lab/access.log | head -2
```

Real output from the machine I ran it on

```
500
    178 10.0.0.9
    175 10.0.0.5
    147 192.168.1.4
86
    134 /login
    126 /static/app.js
    126 /api/v1/orders
    114 /index.html
2224466
1:10.0.0.9 - - [0000] "GET /login HTTP/1.1" 404 891
4:10.0.0.9 - - [0003] "GET /static/app.js HTTP/1.1" 200 4043
```

What it proves: a pipeline is a question asked in order, `uniq` only counts what `sort` put next to each other, and the field numbers come from the file's shape rather than from the command  
What differs on your machine: nothing in these numbers if you ran step 1 as written, and the paths if you did not  

</details>
