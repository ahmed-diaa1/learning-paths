# 4 A certificate that looks valid while the chain is incomplete

Chapter lab: [04-chain-lab.md](04-chain-lab.md)  

## The situation

A tool refuses a connection on one machine  
The same certificate works on another  
And the question is whether the certificate is wrong or the chain beside it is incomplete  

## The command and its output

```
echo | timeout 10 openssl s_client -connect example.com:443 -servername example.com -showcerts 2>/dev/null | grep -c "BEGIN CERTIFICATE"
```

Real output  

```
4
```

## What it proves and what it does not

What it proves  
The server sends four certificates  
And this is the chain that accompanies the certificate itself  

What it does not prove  
It does not prove the chain is complete  
The chain has to reach a trusted root on the machine itself  
And the server does not normally send the root  

And the verification result  

```
echo | timeout 10 openssl s_client -connect example.com:443 -servername example.com 2>/dev/null | grep -E "Verify return code|depth=" | head -5
```

Real output  

```
Verify return code: 0 (ok)
```

## What breaks it

A zero verification code means the chain completed on the machine I ran it on  
The same command on a machine missing an intermediate  
returns a different code, such as unable to get local issuer certificate  

And the case where the command lies  
If the certificate is signed by a root absent from the machine's store  
the tool reports failure while neither the certificate nor the name is at fault  
The machine simply does not know the root  

## Exercise

Count the certificates in the chain  
Read the verification code  
And say what has to exist on the machine for it to pass  

<details>
<summary>Answer</summary>

```
echo | timeout 10 openssl s_client -connect example.com:443 -servername example.com -showcerts 2>/dev/null | grep -c "BEGIN CERTIFICATE"
echo | timeout 10 openssl s_client -connect example.com:443 -servername example.com 2>/dev/null | grep "Verify return code"
```

Real output  

```
4
Verify return code: 0 (ok)
```

Four certificates and a zero code  

What has to exist on the machine is the root the chain reaches  
And the server does not send it with the chain  
So without that root verification fails even when everything else is sound  

</details>
