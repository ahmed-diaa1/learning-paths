# Level one lab: reviewing a server before handover

## The ticket

An internal server is being handed to another team  
And a short review is wanted first  
With fixed items: open ports, sensitive file permissions, high privilege files and logs  

## Step 1: The ports

```
ss -tuln
```

Real output  

```
Netid State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
tcp   LISTEN 0      4096               *:8080            *:*          
```

## Step 2: The sensitive file

```
stat -c '%a %U:%G' /etc/shadow
```

Real output  

```
640 root:shadow
```

## Step 3: The high privilege files

```
find / -xdev -perm -4000 ! -user root -type f 2>/dev/null | wc -l
```

Real output  

```
0
```

## Step 4: The logs

```
ls /var/log/auth.log 2>&1; ls -l ~/.ssh | head -3
```

Real output  

```
ls: cannot access '/var/log/auth.log': No such file or directory
total 4
-rw-r--r-- 1 sandbox sandbox 284 Dec 14 22:46 known_hosts
```

## The analysis

One port listens on every address and that is written as an item needing a decision  
The password file permissions are correct  
No high privilege file sits outside root's ownership  
The login log is absent entirely, which is a missing item in the handover  
And the key directory is 700, which is right  

The report says  
The machine is clean on the first three items  
One item is missing, the login log  
And the open port needs confirmation from the service owner  

## Lab exercise

Run the four steps on your machine  
Write a five line report  
Each line carrying the item, the result and the verdict  

<details>
<summary>Answer</summary>

The report shape  

Ports: the count and the verdict  
Sensitive file: the permission and the verdict  
High privilege files: the count and the verdict  
Logs: present or absent and what is missing  
Key directory: the permission and the verdict  

And the difference between a weak report and a strong one is that every line carries a figure from a command that ran  
Not a word like acceptable or unacceptable without evidence  

</details>
