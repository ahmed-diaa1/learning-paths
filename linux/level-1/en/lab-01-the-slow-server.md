# Level one lab: a slow server and a disk filling up

## The ticket

A server running an internal service has become slow  
Its disk is filling up  
Someone asked whether there are extra users on the machine  
And a short report is wanted before the end of the day  

## Step 1: What eats the memory

```
ps aux --sort=-%mem | head -3
```

Real output  

```
USER        PID %CPU %MEM     VSZ    RSS TTY      STAT START   TIME COMMAND
sandbox     814  0.3  0.4 1265192   8856 ?        Ssl  15:41   0:00 /usr/local/bin/agent-exec-server --mode sealed-boot --port 8080
sandbox    1112  0.0  0.1    7524   3532 ?        R    15:43   0:00 ps aux --sort=-%mem
```

## Step 2: Space

```
df -h / | tail -1; du -sh /usr 2>/dev/null | tail -1
```

Real output  

```
/dev/root       504G   13G  492G   3% /
6.6G	/usr
```

## Step 3: The users

```
awk -F: '$3>=1000 && $7 !~ /(nologin|false)$/ {print $1}' /etc/passwd
```

Real output  

```
sandbox
```

## Step 4: Is anything starting itself

```
ps -p 1 -o comm=; ls /etc/systemd/system | wc -l
```

Real output  

```
runch-agent
14
```

## The analysis

The largest memory consumer holds under one percent  
The disk is only 3 percent used  
One account logs in  
And the units are written as files while whatever starts the machine is not `systemd`  

So the report says  
The machine is not squeezed on memory or space  
There are no extra users  
And what remains is measuring consumption over time rather than one instant  

## Lab exercise

Run the four steps on your machine  
Write a four line report with one figure per line  
And say which figure, had it been different, would have pointed you elsewhere  

<details>
<summary>Answer</summary>

The report looks like  

Memory: the largest consumer holds this many percent  
Space: the root uses this much of that  
Users: this many accounts hold a real shell  
Services: process one is named this and there are this many unit files  

Had the largest consumer been 80 percent the diagnosis would move to memory  
Had space been 95 percent it would move to the disk  
Had the accounts been ten the question would become who added them  
And had process one been `systemd` the question would move to the units  

</details>
