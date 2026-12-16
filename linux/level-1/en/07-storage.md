# 7 A disk that reports free space while writes fail

Chapter lab: [07-storage-lab.md](07-storage-lab.md)  

## The situation

Someone says the disk has plenty of room and writes fail  
The message says no space left on device  
And the question is which disk the write actually lands on  

## The command and its output

```
df -h / | tail -1; lsblk | head -4
```

Real output  

```
/dev/root       504G   13G  492G   3% /
NAME   MAJ:MIN RM   SIZE RO TYPE MOUNTPOINTS
nullb0 252:0    0   250G  0 disk 
zram0  253:0    0     0B  0 disk 
vda    254:0    0   512G  0 disk /
```

## What it proves and what it does not

What it proves  
The root sits on a 504 GB volume with 13 in use  
The physical disk is 512 GB  
And other devices exist that the root does not use  

What it does not prove  
It does not prove there is room for everything  
Space belongs to one disk and another directory may live on another  

And these figures describe reserved space, not what is available for writing  
Part of the disk is held for the system  

## What breaks it

`df` lies in one well known case  
If deleted files are still held open by a running process  
The space is never released and `df` reports room that is not really there  
The evidence is `lsof` or reading the process's `/proc` entries  

And the second case  
Inodes  
If the free inode count runs out writes fail while space remains  
The evidence is `df -i`  

## Exercise

Compare space on the root and on the temporary directory  
Measure a large directory  
And say whether both sit on the same disk  

<details>
<summary>Answer</summary>

```
df -h / /tmp | tail -2; du -sh /usr 2>/dev/null | tail -1
```

Real output  

```
/dev/root       504G   13G  492G   3% /
/dev/root       504G   13G  492G   3% /
6.6G	/usr
```

Both lines point at the same device `/dev/root`  
So `/tmp` is not on a separate disk  
And `/usr` takes 6.6 GB of the 13 in use  
Had `/tmp` been separate the second line would name a different device  

</details>
