# 2 Sessions: who is in now and who came before you

Chapter lab: [02-sessions-lab.md](02-sessions-lab.md)  

The question after any incident is who was logged in to the machine, and the answer is in small tools every Linux has.  

## The tools

`who` shows the sessions open right now, `w` shows them with the load, and `last` reads the record of previous logins.  

## The lab

### Step 1: see the current sessions

```
who
```

Real output:  

```
```

No lines.  

What this proves: no interactive session is open on this machine now, and if there were one you would see a line with the name, the terminal and the login time.  

### Step 2: read the same thing with the load

```
w | head -3
```

Real output:  

```
 08:35:17 up 8 min,  0 users,  load average: 0.00, 0.00, 0.00
USER     TTY      FROM             LOGIN@   IDLE   JCPU   PCPU WHAT
```

The first line carries uptime, user count and load, and the second is the column header.  

What this proves: `w` puts two things on one screen, the general state and the sessions.  

### Step 3: read the record of earlier logins

```
last -n 2
```

Real output:  

```

wtmp begins Mon Dec 14 14:42:18 2026
```

What this proves: the `wtmp` file exists and carries the date recording began, and there are no login lines because nobody logged in interactively.  

Had there been any you would get a line per login with the name, the source and the times in and out.  

### Step 4: understand that some logins are not recorded here

A login through a service, or through `sudo`, does not appear in `who`, because it is not an interactive session.  

What this proves: the question of who got in is not one question, it is three. Who holds an open session, who logged in before, and who raised their privilege. The last one lives in a different file entirely.  

## Wrong ideas

`who` shows everyone who logged in. It shows the sessions open now, and whoever logged in and out is not in it.  

No sessions means nobody got in. It means no session is open, and a login that happened and finished is read from `last` and from service logs.  

## What will differ on your machine

The names and the dates. What stays is asking the three questions together.  

## Something that makes a difference

If you suspect an unauthorised login, do not reboot. Take `w`, `last` and `ss` first, and decide after that.  
