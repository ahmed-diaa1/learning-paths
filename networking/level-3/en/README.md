# Networking level three

## What you can do at the end of this level

You can see a real weakness in a network and prove it by measurement  
Not say the connection is slow  
You read the handshake, the counters, the cookies and the headers  
And you split a VLAN on one link and show the difference  

Plain Egyptian Arabic in the Arabic tree and this English mirror written as English  
And every command output here is real, from a machine I ran it on  

## Chapter shape

Every chapter opens with a situation from real work  
Then the command and its real output  
Then what the output proves and what it does not prove  
Then the case where the command itself lies  
And it ends with an exercise whose answer sits hidden below it  

## Chapters

- 1 [The TLS handshake, step by step](01-tls-handshake.md): read the version, the cipher and the protocol they agreed
- 2 [The counters that climb on their own](02-counters.md): read interface counters and connection counters and know the difference
- 3 [Repeated measurement](03-measuring.md): measure ten times and summarise with the median and the worst case
- 4 [The same name, different answers](04-same-name.md): understand why the order changes and the cache time moves
- 5 [The session and cookies](05-cookies.md): see the cookie as it is stored and read its three attributes
- 6 [Compression and caching](06-compression-and-cache.md): read the headers and see what is stored and what is sent
- 7 [Browser headers](07-browser-headers.md): read the headers the browser sends and what they mean
- 8 [Request bodies](08-request-bodies.md): see what goes out in the request and what comes back
- 9 [VLANs on one link](09-vlan.md): split two networks on one link and show that it is not isolation
- 10 [Trunking](10-trunk.md): carry more than one VLAN over one link and see the tag on both ends

## Chapter status

Chapter nine is written in the full shape with real output  
Chapters one to eight are still in the older, shorter shape and are being rewritten one after another  
And anything I could not run on this machine says so inside the chapter  

## Chapter labs

Every chapter has a lab of its own in the same folder: the commands, the output, and what to do when your output differs

- [Chapter 9 lab: two networks on one link, and prove the difference](09-vlan-lab.md)
- [Chapter 10 lab: two tags on one link](10-trunk-lab.md)

## How to use it

Read the whole chapter before the exercise  
The exercise is full steps with the command, the output and what the output proves  
And your figures will differ, because no two machines are the same  
