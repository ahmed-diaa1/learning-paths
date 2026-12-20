# Chapter 4 lab: a check you run again, not a check you ran once

Chapter: [04-cadence.md](04-cadence.md)  

The lab for chapter 4 alone  
Expected time is fifteen minutes  

## What you will do

Write a four line script that records three figures with the date  
Run it twice and compare the two records  
And see what a clean comparison looks like, so a dirty one will stand out later  

## What you need

Linux with `sh`, `date`, `ss`, `find`, `diff`  
Nothing that needs root  

## Steps

1 Write the check

```
cat > /tmp/lab/check.sh <<'EOS'
#!/bin/sh
day=$(date -u +%Y-%m-%d)
listeners=$(ss -ltn | grep -c LISTEN)
suid=$(find / -perm -4000 -type f 2>/dev/null | wc -l)
echo "$day listeners=$listeners suid=$suid"
EOS
chmod +x /tmp/lab/check.sh
```

2 Run it, and read what it recorded

```
/tmp/lab/check.sh
```

3 Run it again next month, and compare the two records

```
/tmp/lab/check.sh > /tmp/lab/r1.txt
/tmp/lab/check.sh > /tmp/lab/r2.txt
diff /tmp/lab/r1.txt /tmp/lab/r2.txt
echo "diff exit=$?"
```

## What success looks like

Step 2 prints one line with the date and the two counts  
Step 3 prints nothing from `diff` and exits `0`, because the two records are identical apart from nothing at all  

That silence is the baseline: next month, a line from `diff` will mean one of the three figures moved, and you will have the old line beside it  
If your two runs differ, something on the machine changed between them, which is exactly what the check is for and worth chasing before you dismiss it  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: not-reproducible -->

<!-- labcheck: needs /tmp/lab -->

This output depends on state an earlier chapter created, and the steps above assume it is there

```
/tmp/lab/check.sh
/tmp/lab/check.sh > /tmp/lab/r1.txt; /tmp/lab/check.sh > /tmp/lab/r2.txt; cat /tmp/lab/r1.txt; diff /tmp/lab/r1.txt /tmp/lab/r2.txt; echo "diff exit=$?"
```

Real output from the machine I ran it on

This output depends on state an earlier chapter created, and the steps above assume it is there

```
2026-12-20 listeners=0 suid=19
2026-12-20 listeners=0 suid=19
diff exit=0
```

What it proves: a check is a recorded figure with a date, the comparison is a command rather than a memory, and an empty diff is the good answer  
What differs on your machine: the counts, and the date  

</details>
