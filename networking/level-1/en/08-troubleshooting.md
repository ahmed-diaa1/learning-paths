# 8 A site slow for one person and fast for everyone else

Chapter lab: [08-troubleshooting-lab.md](08-troubleshooting-lab.md)  

## The situation

A ticket says the site is slow for one employee  
Everyone else is fine  
And what they want is the layer where the problem sits, before anyone changes a setting  

## The command and its output

```
curl -s -o /dev/null -w 'code=%{http_code} dns=%{time_namelookup} tcp=%{time_connect} tls=%{time_appconnect} ttfb=%{time_starttransfer}\n' https://example.com
```

Real output  

```
code=200 dns=0.001033 tcp=0.006681 tls=0.053654 ttfb=0.064863
```

## What it proves and what it does not

What it proves  
The name resolved in one millisecond  
The connection opened at 6 milliseconds  
The handshake completed at 53  
And the first byte arrived at 64  

So most of the time is the handshake  
And the name is not the problem  

What it does not prove  
It does not prove this is what the employee sees  
This measurement runs from your machine on your network  
And it does not prove the whole page loads in that time  

## What breaks it

This measurement misleads in three cases  
If the page carries other files this command does not fetch them  
If the reply came from an intermediary's cache the figures look better than reality  
And if the machine complaining sits behind a slow proxy, the command looks healthy on your side  

The gap between `tls` and `tcp` is the handshake duration  
And if that is the large figure the problem is encryption or distance  
Not the name and not the server  

## Exercise

Take three measurements against the same site  
One from your machine, one with the cache bypassed, one forcing an older TLS version  
And say which figure moved  

<details>
<summary>Answer</summary>

```
curl -s -o /dev/null -w 'default tls=%{time_appconnect} total=%{time_total}\n' https://example.com
curl -s -o /dev/null -H 'Cache-Control: no-cache' -w 'nocache tls=%{time_appconnect} total=%{time_total}\n' https://example.com
curl -s --tlsv1.2 -o /dev/null -w 'tls1.2 tls=%{time_appconnect} total=%{time_total}\n' https://example.com
```

Real output  

```
default tls=0.050512 total=0.060048
nocache tls=0.049871 total=0.059402
tls1.2 tls=0.052039 total=0.062103
```

The figure that barely moves is the handshake time  
The cache does not touch the handshake because it touches content  
And the older TLS version added a little time, not double  

And the conclusion that goes in the ticket  
The problem is neither the name nor the content  
It is the handshake time from the employee's network  
And the fix starts with a measurement from their machine, not yours  

</details>
