# 2 The answer that does not fit

Chapter lab: [02-truncation-lab.md](02-truncation-lab.md)  

DNS usually asks over UDP  
UDP has no agreed size other than the one you state in the query  

If the answer is larger than that size the server does not send half an answer  
It sends an empty reply carrying a mark that the content was cut  
And whoever asked repeats the query over TCP  

This chapter shows you that mark directly, then shows how the full answer arrives  

## The exercise

### Step 1: Ask with a deliberately small size

```
dig +bufsize=64 github.com TXT
```

`+bufsize=64` tells the server you are willing to receive only 64 bytes in the reply  
The `TXT` records on that name are many and long  

Real output, trimmed  

```
;; Truncated, retrying in TCP mode.

;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 24519
;; flags: qr rd ra; QUERY: 1, ANSWER: 24, AUTHORITY: 0, ADDITIONAL: 1

github.com.		300	IN	TXT	"TAILSCALE-xOzoDvFUzZr5YYVCQFuD"
github.com.		300	IN	TXT	"v=spf1 ip4:192.30.252.0/22 ..."
;; Query time: 12 msec
```

The first line is the one that matters  
`dig` saw the reply was cut, so it repeated the query over TCP on its own and fetched the whole answer  
`ANSWER: 24` means the answer you are reading came from the TCP attempt, not from UDP  

What this proves  
The tool hides a whole attempt from you  
The line saying `Truncated` is the only evidence it happened  

### Step 2: Turn off the retry and look at the cut reply itself

```
dig +ignore +bufsize=64 github.com TXT
```

`+ignore` stops `dig` from repeating over TCP  
So you see the reply that arrived over UDP exactly as it came  

Real output  

```
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 42400
;; flags: qr tc rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 0, ADDITIONAL: 1

;; OPT PSEUDOSECTION:
; EDNS: version: 0, flags:; udp: 1232
;; QUESTION SECTION:
;github.com.			IN	TXT

;; Query time: 4 msec
;; SERVER: 172.21.0.1#53(172.21.0.1) (UDP)
;; MSG SIZE  rcvd: 39
```

Compare with the step before  
The `tc` flag is now present  
`ANSWER: 0` means not a single record is in the reply  
`MSG SIZE rcvd: 39` means 39 bytes arrived  

What this proves  
A truncated reply is not a partial reply  
It is a complete structure with empty content and a mark saying more exists behind it  

### Step 3: Take the same answer over TCP

```
dig +tcp +bufsize=64 github.com TXT
```

Real output, trimmed  

```
;; flags: qr rd ra; QUERY: 1, ANSWER: 24, AUTHORITY: 0, ADDITIONAL: 1

github.com.		234	IN	TXT	"TAILSCALE-xOzoDvFUzZr5YYVCQFuD"
```

`+tcp` sends the whole query over TCP  
`+bufsize=64` now means nothing because TCP splits a stream as it likes  

One small observation  
The TTL here is 234 instead of 300  
This reply came from the resolver cache after a few seconds had run off the original fetch  

What this proves  
The size limit belongs to UDP, not to DNS  
The query is identical, the system is identical, and the difference sits in the transport layer  

### Step 4: Measure the real reply size

```
dig +bufsize=4096 github.com TXT | grep -E 'MSG SIZE|flags|ANSWER:'
```

Real output  

```
;; flags: qr rd ra; QUERY: 1, ANSWER: 24, AUTHORITY: 0, ADDITIONAL: 1
;; MSG SIZE  rcvd: 1991
```

The whole answer is 1991 bytes  
Far above 64 and above 512 as well  
512 was the old ceiling before `EDNS`  

What this proves  
`EDNS` is not a small optimisation  
It is what made large answers possible over UDP in the first place  

### Step 5: See the difference between the two ceilings

```
dig +bufsize=512 github.com TXT +ignore | grep -E 'MSG SIZE|flags|ANSWER:'
```

Real output  

```
;; flags: qr tc rd ra; QUERY: 1; ANSWER: 0
;; MSG SIZE  rcvd: 39
```

The same truncated result as 64  
Because the answer is 1991 bytes  
So any ceiling below 1991 cuts it  

What this proves  
What decides truncation is the size of the answer itself  
The ceiling you send is only the maximum you accepted  

### Step 6: See who picked the ceiling in the first place

```
dig github.com A | sed -n '/PSEUDOSECTION/,+2p'
```

Real output  

```
;; OPT PSEUDOSECTION:
; EDNS: version: 0, flags:; udp: 1232
```

1232 is the ceiling `dig` sends by default  
You did not choose it  
The `dig` build on this machine chose it  

What this proves  
The ceiling comes from the client  
The server respects it  
Whoever controls the query controls the answer size  

### Step 7: Why a ceiling exists at all

A large reply over UDP gets split into fragments  
Losing any one fragment loses the whole reply  
And those fragments can be used to amplify an attack  

So a ceiling exists  
And that is also why the server prefers to truncate rather than send many fragments  

What this proves  
The `tc` flag is not a server fault  
It is a signal that both sides agreed UDP is the wrong place for this answer  

## What changes on your machine

The default ceiling in your `dig` build may be a different number  
The TTL will differ  
And the size of the `TXT` reply for `github.com` changes whenever they add another verification line  

To see the truncated reply as it is, use `+ignore`  
To measure an answer's size, `grep` the `MSG SIZE` line  
