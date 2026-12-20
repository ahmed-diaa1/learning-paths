# Chapter 9 lab: four steps in order, on a small incident you make yourself

Chapter: [09-incident.md](09-incident.md)  

The lab for chapter 9 alone  
Expected time is twenty minutes  

## What you will do

Make a small change on your machine that looks like something happened, then walk the first four steps of an incident in order: what changed, who is here, what is listening, and what you preserved  
The point is the order, not the change  

## What you need

Linux with `touch`, `find`, `who`, `ss`, `sha256sum`, `cp`  
Nothing that needs root  

## Steps

1 Make the change

```
mkdir -p /tmp/lab/incident && cd /tmp/lab/incident
touch note.txt && echo 'someone was here' > note.txt
```

2 Step one: what changed in the last ten minutes

```
find /tmp/lab -newermt '-10 minutes' -type f 2>/dev/null | head -5
```

3 Step two and three: who is here, and what is listening

```
who
ss -ltn | grep -c LISTEN
```

4 Step four: preserve before you touch anything

```
cp /tmp/lab/incident/note.txt /tmp/lab/incident/note.txt.copy
sha256sum /tmp/lab/incident/note.txt /tmp/lab/incident/note.txt.copy
```

## What success looks like

Step 2 lists the files that changed, and your new file is in the list  
Step 3 prints nobody logged in and a count of listeners  
Step 4 prints two identical hashes, one for the file and one for the copy  

The order matters because step four has to happen before you clean anything up, and because a count taken before you know what changed is a number without a question  
Two identical hashes prove the copy is the same bytes, which is what makes it evidence rather than a backup  
If step 2 lists files you did not expect, those come first in your notes, before the one you made  

## Mark yourself

<details>
<summary>Answer</summary>

```
find /tmp/lab -newermt '-10 minutes' -type f 2>/dev/null | head -5
who
ss -ltn | grep -c LISTEN
sha256sum /tmp/lab/incident/note.txt /tmp/lab/incident/note.txt.copy
```

Real output from the machine I ran it on

```
/tmp/lab/incident/note.txt.copy
/tmp/lab/incident/note.txt
0
250f62f7427a5f420ea8c98b764390d0c65ee353e143fd07b43adf5beca2ffca  /tmp/lab/incident/note.txt
250f62f7427a5f420ea8c98b764390d0c65ee353e143fd07b43adf5beca2ffca  /tmp/lab/incident/note.txt.copy
```

What it proves: four steps in order produce a record someone else can follow, and preserving a file with its hash is the difference between a story and evidence  
What differs on your machine: which files changed and the listener count  

</details>
