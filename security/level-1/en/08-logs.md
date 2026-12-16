# 8 A log that is not there and nobody knows who logged in

Chapter lab: [08-logs-lab.md](08-logs-lab.md)  

## The situation

Someone reports a suspicious login  
And the question is what the logs say  
And the log you want is not there at all  

## The command and its output

```
ls /var/log | head -5; ls -l /var/log/auth.log
```

Real output  

```
alternatives.log
apt
bootstrap.log
btmp
dpkg.log
ls: cannot access '/var/log/auth.log': No such file or directory
```

## What it proves and what it does not

What it proves  
Logs exist in the directory  
And the login log `auth.log` is absent entirely  

What it does not prove  
It does not prove nobody logged in  
An absent log is not an absent event  

And the difference between present, empty and absent  
Present and empty means the program writes and there were no events  
Absent means the program is not writing to disk  

## What breaks it

This command lies in one important case  
If logs are written somewhere else  
some systems write to a central log rather than a text file  

And the second case  
With log rotation the log may be closed and compressed  
and the information is there, just in another file  

## Exercise

Show the first five logs in the directory  
Then check whether the login log exists  
And say what you can prove in each case  

<details>
<summary>Answer</summary>

```
ls /var/log | head -5
ls -l /var/log/auth.log 2>&1
```

Real output  

```
alternatives.log
apt
bootstrap.log
btmp
dpkg.log
ls: cannot access '/var/log/auth.log': No such file or directory
```

There are logs proving the system writes events  
And the login log is absent  

What you can prove is that no login log exists on disk  
What you cannot prove is that nobody logged in  
And that difference is what goes in the report instead of someone saying there is no trace  

</details>
