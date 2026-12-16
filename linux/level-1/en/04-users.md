# 4 A privilege that showed up where nobody expected

Chapter lab: [04-users-lab.md](04-users-lab.md)  

## The situation

Someone says they hold rights on a machine and cannot tell where from  
The first question is their actual identity on the system  
Not the name they log in with  

## The command and its output

```
id
```

Real output  

```
uid=1000(sandbox) gid=1000(sandbox) groups=1000(sandbox)
```

## What it proves and what it does not

What it proves  
The user number is 1000  
The primary group is 1000  
And the account belongs to no other group  

What it does not prove  
It does not prove there is no administrative right  
A right can come from a `sudoers` entry rather than a group  
And it does not prove no file grants access by name through extra rules  

Groups are read at login  
So a group added after login needs a fresh login to take effect  

## What breaks it

This command reports the current identity  
But a script run from `cron` or from a service has a different identity and different groups  

And the case where it lies  
If the user database is served centrally, or `/etc/passwd` is stale in cache  
`id` may show one thing while the service holds another  

## Exercise

Show the user number and the groups with two different commands  
Compare the result  
And say why they could differ  

<details>
<summary>Answer</summary>

```
id -u; id -G; groups
```

Real output  

```
1000
1000
sandbox
```

One number and one group  
But `id -G` returns numbers while `groups` returns names  
With many groups `id -G` lists them all on one line while `groups` shows names  
And the real difference appears inside an old session after your rights changed  

</details>
