# 5 A high load figure on a machine that is not busy

Chapter lab: [05-load-lab.md](05-load-lab.md)  

## The situation

A dashboard says the load is high  
The machine answers normally  
And the question is the difference between the load figure and real work  

## The command and its output

```
cat /proc/loadavg; nproc; cat /proc/pressure/cpu
```

Real output  

```
0.00 0.00 0.00 2/76 1540
1
some avg10=0.00 avg60=0.00 avg300=0.00 total=2056750
full avg10=0.00 avg60=0.00 avg300=0.00 total=0
```

## What it proves and what it does not

What it proves  
The load average over one, five and fifteen minutes is zero  
There is one core  
Two processes of 76 are in a runnable state  
And processor pressure is zero in the averages  

What it does not prove  
It does not prove the machine will not struggle shortly  
This figure is an average, not a forecast  

And what load means  
It is the count of processes waiting for the processor or running on it  
A figure of 1 means one core fully busy  
And `2/76` means two runnable out of 76 present  

## What breaks it

Load is compared against the core count  
A load of 4 on one core is heavy pressure  
The same figure on four cores is half the pressure  

And the case where the command lies  
Processes waiting on disk add to load  
So a machine running a backup shows high load while its processor is idle  

## Exercise

Read the load figure and the core count  
Compare with the pressure file  
And say whether the load is really high  

<details>
<summary>Answer</summary>

```
cat /proc/loadavg | cut -d" " -f1-3; nproc; grep "^some" /proc/pressure/cpu
```

Real output  

```
0.00 0.00 0.00
1
some avg10=0.00 avg60=0.00 avg300=0.00 total=2056750
```

Load is zero across all three windows  
There is one core  
And processor pressure is zero in the averages  

The verdict is that load is not high  
And had the dashboard shown a high figure its source would be something else, such as waiting on disk  
And reading pressure rather than load alone is what separates them  

</details>
