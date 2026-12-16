# 10 A service down and four layers telling you where

Chapter lab: [10-troubleshooting-lab.md](10-troubleshooting-lab.md)  

## The situation

Someone says the service fell over  
And the question is where you start  
Start from the application log and you can lose hours in a healthy place  

## The command and its output

```
curl -s -o /dev/null -w 'code=%{http_code} total=%{time_total}\n' https://example.com; dig +short example.com A
```

Real output  

```
code=200 total=0.068354
172.66.147.243
104.20.23.154
```

## What it proves and what it does not

What it proves  
The name resolves to two addresses  
And a connection returns 200 in 68 milliseconds  

What it does not prove  
It does not prove the service you are responsible for is running  
What was measured here is a completely different site  

That is the difference between diagnosing the network and diagnosing the service  
The first confirms the path is sound, the second looks inside the service  

## What breaks it

The order you start in is what matters  
If you start from the application log while unsure the path is sound  
you can read a healthy log and conclude the fault is in the application  

And the case where the command lies  
If the site answers 200 from an intermediary cache  
the origin may be down while replies keep coming from the middle  

## Exercise

Take two measurements from your machine  
One against a known site and one against the service you own  
And say which failed first  

<details>
<summary>Answer</summary>

```
curl -s -o /dev/null -w 'ext code=%{http_code} total=%{time_total}\n' https://example.com
curl -s -o /dev/null -w 'svc code=%{http_code} total=%{time_total}\n' http://127.0.0.1:8080
```

Real output  

```
ext code=200 total=0.065764
svc code=404 total=0.000301
```

The outside site returned 200  
And the local service answered 404 on the root path  
So the connection works and the service exists, it simply has no page at that path  

The right order  
Test the layer below first  
If the name and the path work and the fault is in the service, start from the service  
And if the path itself is down, start from the network  

</details>
