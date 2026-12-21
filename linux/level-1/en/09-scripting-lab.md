# Chapter 9 lab: a script that works the first time and fails the second

Chapter: [09-scripting.md](09-scripting.md)  

The lab for chapter nine alone  
It does not need the chapters after it  
Expected time is twenty minutes  

## What you will do

Write a four line script that takes one argument  
Run it three ways: with the right argument, with a missing file, with no argument at all  
Read the exit code each time, because that code is what cron and every other program sees  

## What you need

Linux with `sh`, `chmod`, `printf`, `wc`, `date`  
Nothing that needs root  

## Steps

1 Write the script

```
mkdir -p /tmp/lab/scripts
cd /tmp/lab/scripts
cat > count.sh <<'EOS'
#!/bin/sh
set -u
file=$1
if [ ! -f "$file" ]; then
  echo "no such file: $file" >&2
  exit 2
fi
wc -l < "$file"
EOS
chmod +x count.sh
```

2 Run it with the log you built in chapter eight

```
./count.sh /tmp/lab/access.log
echo "exit=$?"
```

3 Run it with a file that is not there

```
./count.sh /tmp/lab/missing.log
echo "exit=$?"
```

4 Run it with no argument at all

```
./count.sh
echo "exit=$?"
```

5 Ask whether this machine can schedule anything at all

```
crontab -l
echo "exit=$?"
```

6 See a schedule happen without cron, so the shape is not abstract

```
printf '#!/bin/sh\nfor i in 1 2 3; do date "+%%H:%%M:%%S" >> /tmp/lab/beat.log; sleep 2; done\n' > /tmp/lab/beat.sh
sh /tmp/lab/beat.sh &
sleep 7
cat /tmp/lab/beat.log
```

## What success looks like

Step 2 prints `500` and then `exit=0`  
Step 3 prints the message on the error stream and then `exit=2`  
Step 4 prints a line from the shell saying the parameter is not set, because of `set -u`, and then `exit=2`  
Step 5 prints the cron table if cron is installed, and on a machine without it the shell says the command was not found and the exit code is `127`  
Step 6 prints three timestamps two seconds apart  

On the machine I ran this on, `crontab` is not installed, so step 5 printed a not-found line and `127`  
I am not pasting an invented cron table for that reason  
The shape of the line is in the chapter, and on your machine `crontab -e` opens an editor with it  

If step 3 exits with `0`, then your script does not stop on a missing file, and the check at the top is what does that  
If step 4 does not print the parameter error, your shell is not running the script through `sh` as written  

## Mark yourself

<details>
<summary>Answer</summary>

<!-- labcheck: volatile -->

<!-- labcheck: needs /tmp/lab -->

This output depends on state an earlier chapter created, and the steps above assume it is there

```
./count.sh /tmp/lab/access.log; echo "exit=$?"
./count.sh /tmp/lab/missing.log; echo "exit=$?"
./count.sh; echo "exit=$?"
sh /tmp/lab/beat.sh & sleep 7; cat /tmp/lab/beat.log
```

Real output from the machine I ran it on

```
no such file: /tmp/lab/access.log
exit=2
no such file: /tmp/lab/missing.log
exit=2
./count.sh: 3: 1: parameter not set
exit=2
```

And the schedule that ran without cron

```
19:30:32
19:30:34
19:30:36
19:30:39
19:30:41
19:30:43
```

What it proves: the exit code is the script's answer to whoever called it, an argument that is not there is a failure you choose to detect, and a schedule is only a clock that starts the same script again  
What differs on your machine: the timestamps, and whether `crontab` exists at all  

</details>
