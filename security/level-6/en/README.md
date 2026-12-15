# Security level six

This is level six, after [level five](../level-5/en/README.md)  
That one read the machine from outside  
This one asks whether what is on disk is what should be there  

Plain Egyptian Arabic for the original, technical terms in English as an engineer says them  
Every command output here is real, from a machine I ran it on  

## Chapters

- 1 [Is the file on disk what was installed](01-is-the-file-what-was-installed.md): tie a file to its package, check its fingerprint, and read the exit code correctly
- 2 [Mount options rule over files before permissions do](02-mount-options.md): read the mount options and see the missing protection on temporary directories
- 3 [A checksum says whether the file changed, not who sent it](03-checksum-is-not-identity.md): compute a checksum, change one byte, and separate integrity from identity
- 4 [Who can become root](04-who-can-become-root.md): count the accounts, see who holds a shell, and read who sits in the privilege group

## Level status

This level is still being written  
Chapter one is finished on real output  

Coming next  
a chapter on verifying files you downloaded without a package manager  
a chapter on known flaws and tying a package version to the report about it  

## About the output

Every command output above is real, from a machine I ran the exercises on  
Your results will differ  
