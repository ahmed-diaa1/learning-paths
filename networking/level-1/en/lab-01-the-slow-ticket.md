# Level one lab: one ticket and four layers

## The ticket

A company site resolves to two addresses  
One employee says the site is slow and sometimes returns an error page  
Everyone else is fine  
And the manager wants one line of answer before the day ends  

## Step 1: What the name returns

```
dig +short example.com A; dig example.com A | grep -E 'ANSWER:|SERVER'
```

Real output  

```
172.66.147.243
104.20.23.154
;; ANSWER: 2
;; SERVER: 172.21.0.1#53(172.21.0.1) (UDP)
```

## Step 2: Does each address answer

```
for ip in 172.66.147.243 104.20.23.154; do printf '%s ' $ip; curl -s -o /dev/null -w 'code=%{http_code} tls=%{time_appconnect}\n' --resolve example.com:443:$ip https://example.com; done
```

Real output  

```
172.66.147.243 code=200 tls=0.050329
104.20.23.154 code=200 tls=0.050829
```

## Step 3: The path from the machine

```
ip route get 104.20.23.154; ip neigh
```

Real output  

```
104.20.23.154 via 172.20.0.1 dev eth0 src 172.20.6.228 uid 1000 
    cache 
172.20.0.1 dev eth0 lladdr de:ad:be:ef:ba:be DELAY
```

## Step 4: The state on the ports

```
ss -tan | awk 'NR>1{print $1}' | sort | uniq -c
```

Real output  

```
      1 ESTAB
      1 FIN-WAIT-1
      1 LISTEN
      2 TIME-WAIT
```

## The analysis

Both addresses answer at about the same speed  
The path is one route with nothing strange in the table  
And the port states are ordinary, with one established connection  

So the problem is not the name, not the server, and not routing on your machine  
What remains is the path from the employee's own machine  
And the answer in the ticket is written like this  

The name returns two addresses and both answer from here in about 50 milliseconds for the handshake  
The measurement from the employee's network is what has to happen before any setting changes  

## Lab exercise

Run the same four steps against a site you choose  
Write a two line answer with one figure per layer  
And say which figure, if it were large, would point you at a different layer  

<details>
<summary>Answer</summary>

An acceptable answer is built on real figures from your machine  
And the shape is  

The name returned this in this many milliseconds  
The connection opened in this  
The handshake completed in this  
And the path goes from this interface through this gateway  

If `dns` were the large one the problem is resolution  
If `tcp` were the large one it is the network or reachability  
If `tls` were the large one it is encryption or the certificate  
And if `ttfb` were the large one the server itself is slow to answer  

</details>
