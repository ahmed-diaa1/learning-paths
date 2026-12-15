# Networking level six

This is level six, after [level five](../level-5/en/README.md)  
That one took apart the name, the query and the timing  
This one takes apart the request's own time and measures each stage on its own  

Plain Egyptian Arabic for the original, technical terms in English as an engineer says them  
Every command output here is real, from a machine I ran it on  

## Chapters

- 1 [Page time broken into its parts](01-page-time-broken-down.md): measure name, connection, handshake and first byte on one line, then subtract each part
- 2 [One connection is worth six](02-connection-reuse.md): compare a request on an existing connection with one on a new connection, same site
- 3 [Compression and caching decide size and time](03-compression-and-cache.md): measure size before and after compression, then use the fingerprint to skip the download
- 4 [Headers that protect the browser, not the server](04-browser-headers.md): read the protection headers and compare a site that sends them with one that does not
- 5 [The body that gets sent and the limit that stops it](05-request-bodies.md): run a small server and measure a request body and the upload size

## Level status

This level is still being written  
The first two chapters are finished on real output  

Coming next  
a chapter on compression and encryption and their effect on time  
a chapter on HTTP caching and the headers that control it  

## About the output

Every command output above is real, from a machine I ran the exercises on  
Your numbers will differ  
