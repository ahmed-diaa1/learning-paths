# 2 Memory reported as free while the machine kills processes

Chapter lab: [02-memory-lab.md](02-memory-lab.md)  

## The situation

A command falls over on a server with no message  
And the first question is the memory actually available, not the big number on the first line  

## The command and its output

```
free -m | head -2; grep -E "MemAvailable|Cached" /proc/meminfo | head -2
```

Real output  

```
               total        used        free      shared  buff/cache   available
Mem:            1993          79        1221           0         692        1677
MemAvailable:    1718260 kB
Cached:           158960 kB
```

## What it proves and what it does not

What it proves  
The machine holds about 2 GB  
What is actually available is 1677 MB  
And 692 MB sits in cache  

What it does not prove  
It does not prove there is room for a large request  
The available figure assumes the cache can be released  

And the difference between `free` and `available`  
`free` is what is entirely unused  
`available` is what could become free once the cache is released  

## What breaks it

`available` is an estimate, not a promise  
If a process asks for more than is available  
the kernel may kill another process rather than refuse the request  

And the case where the command lies  
Inside a container with a memory ceiling  
`free` reads the whole machine's memory, not the container's ceiling  
And the real ceiling lives in `/sys/fs/cgroup`  

## Exercise

Read the three figures  
Compare available with total  
And say what percentage is really available  

<details>
<summary>Answer</summary>

```
free -m | awk 'NR==2{printf "total=%s available=%s percent=%.0f%%\n", $2, $7, $7*100/$2}'
```

Real output  

```
total=1993 available=1677 percent=84%
```

84 percent of the total is available  
The cache holds part of the rest and can be released  

And what goes in the report is that the machine is not squeezed  
And that the figure that matters is available, not free  

</details>
