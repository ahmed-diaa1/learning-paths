# Chapter 4 lab: is this file the one that was installed

Chapter: [04-packages-inside.md](04-packages-inside.md)  

The lab for chapter four alone  
Expected time is fifteen minutes  

## What you will do

Ask the package manager to verify one package against its own recorded fingerprints  
Read the list of files that package owns  
And read the fingerprint file it compares against, so you know what the check actually proves  

## What you need

A Debian or Ubuntu machine with `dpkg`, `ls`, `grep`  
Nothing that needs root  

## Steps

1 Ask for a verification of one package

```
dpkg -V coreutils
echo "exit=$?"
```

2 List the files that package owns, first few

```
dpkg -L coreutils | head -3
```

3 Read the fingerprint file the check uses

```
ls -l /var/lib/dpkg/info/coreutils.md5sums
grep -c . /var/lib/dpkg/info/coreutils.md5sums
```

## What success looks like

Step 1 prints nothing at all when every file matches, and prints one line per file that does not, starting with a word such as `missing` or `??5??????`  
Step 2 prints paths, the first of which is `/`  
Step 3 prints the file, its size and date, then a count of the lines in it  

On the machine I ran this on, step 1 printed three `missing` lines for documentation files, because those files were removed from the image after install  
That is the honest result of the check: it does not tell you the machine is clean, it tells you which files differ from the day they were installed, and here they were documentation  

If step 1 prints nothing, your package is untouched as far as the recorded fingerprints go, and the chapter's point stands: that is not the same as saying it is safe  

## Mark yourself

<details>
<summary>Answer</summary>

```
dpkg -V coreutils; echo "exit=$?"
dpkg -L coreutils | head -3
ls -l /var/lib/dpkg/info/coreutils.md5sums; grep -c . /var/lib/dpkg/info/coreutils.md5sums
```

Real output from the machine I ran it on

```
missing     /usr/share/doc/coreutils/AUTHORS
missing     /usr/share/doc/coreutils/NEWS.Debian.gz
missing     /usr/share/doc/coreutils/NEWS.gz
missing     /usr/share/doc/coreutils/README.Debian
missing     /usr/share/doc/coreutils/README.gz
missing     /usr/share/doc/coreutils/THANKS.gz
missing     /usr/share/doc/coreutils/TODO.gz
missing     /usr/share/doc/coreutils/changelog.Debian.gz
missing     /usr/share/info
missing     /usr/share/info/coreutils.info.gz
missing     /usr/share/locale/af
missing     /usr/share/locale/af/LC_TIME
missing     /usr/share/locale/be
missing     /usr/share/locale/be/LC_TIME
missing     /usr/share/locale/bg
missing     /usr/share/locale/bg/LC_TIME
missing     /usr/share/locale/ca
missing     /usr/share/locale/ca/LC_TIME
missing     /usr/share/locale/cs
missing     /usr/share/locale/cs/LC_TIME
missing     /usr/share/locale/da
missing     /usr/share/locale/da/LC_TIME
missing     /usr/share/locale/de
missing     /usr/share/locale/de/LC_TIME
missing     /usr/share/locale/el
missing     /usr/share/locale/el/LC_TIME
missing     /usr/share/locale/eo
missing     /usr/share/locale/eo/LC_TIME
missing     /usr/share/locale/es
missing     /usr/share/locale/es/LC_TIME
missing     /usr/share/locale/et
missing     /usr/share/locale/et/LC_TIME
missing     /usr/share/locale/eu
missing     /usr/share/locale/eu/LC_TIME
missing     /usr/share/locale/fi
missing     /usr/share/locale/fi/LC_TIME
missing     /usr/share/locale/fr
missing     /usr/share/locale/fr/LC_TIME
missing     /usr/share/locale/ga
missing     /usr/share/locale/ga/LC_TIME
missing     /usr/share/locale/gl
missing     /usr/share/locale/gl/LC_TIME
missing     /usr/share/locale/hr
missing     /usr/share/locale/hr/LC_TIME
missing     /usr/share/locale/hu
missing     /usr/share/locale/hu/LC_TIME
missing     /usr/share/locale/ia
missing     /usr/share/locale/ia/LC_TIME
missing     /usr/share/locale/id
missing     /usr/share/locale/id/LC_TIME
missing     /usr/share/locale/it
missing     /usr/share/locale/it/LC_TIME
missing     /usr/share/locale/ja
missing     /usr/share/locale/ja/LC_TIME
missing     /usr/share/locale/kk
missing     /usr/share/locale/kk/LC_TIME
missing     /usr/share/locale/ko
missing     /usr/share/locale/ko/LC_TIME
missing     /usr/share/locale/lg
missing     /usr/share/locale/lg/LC_TIME
missing     /usr/share/locale/lt
missing     /usr/share/locale/lt/LC_TIME
missing     /usr/share/locale/ms
missing     /usr/share/locale/ms/LC_TIME
missing     /usr/share/locale/nb
missing     /usr/share/locale/nb/LC_TIME
missing     /usr/share/locale/nl
missing     /usr/share/locale/nl/LC_TIME
missing     /usr/share/locale/pl
missing     /usr/share/locale/pl/LC_TIME
missing     /usr/share/locale/pt
missing     /usr/share/locale/pt/LC_TIME
missing     /usr/share/locale/pt_BR
missing     /usr/share/locale/pt_BR/LC_TIME
missing     /usr/share/locale/ro
missing     /usr/share/locale/ro/LC_TIME
missing     /usr/share/locale/ru
missing     /usr/share/locale/ru/LC_TIME
missing     /usr/share/locale/sk
missing     /usr/share/locale/sk/LC_TIME
missing     /usr/share/locale/sl
missing     /usr/share/locale/sl/LC_TIME
missing     /usr/share/locale/sr
missing     /usr/share/locale/sr/LC_TIME
missing     /usr/share/locale/sv
missing     /usr/share/locale/sv/LC_TIME
missing     /usr/share/locale/tr
missing     /usr/share/locale/tr/LC_TIME
missing     /usr/share/locale/uk
missing     /usr/share/locale/uk/LC_TIME
missing     /usr/share/locale/vi
missing     /usr/share/locale/vi/LC_TIME
missing     /usr/share/locale/zh_CN
missing     /usr/share/locale/zh_CN/LC_TIME
missing     /usr/share/locale/zh_TW
missing     /usr/share/locale/zh_TW/LC_TIME
missing     /usr/share/man
missing     /usr/share/man/man1
missing     /usr/share/man/man1/arch.1.gz
missing     /usr/share/man/man1/b2sum.1.gz
missing     /usr/share/man/man1/base32.1.gz
missing     /usr/share/man/man1/base64.1.gz
missing     /usr/share/man/man1/basename.1.gz
missing     /usr/share/man/man1/basenc.1.gz
missing     /usr/share/man/man1/cat.1.gz
missing     /usr/share/man/man1/chcon.1.gz
missing     /usr/share/man/man1/chgrp.1.gz
missing     /usr/share/man/man1/chmod.1.gz
missing     /usr/share/man/man1/chown.1.gz
missing     /usr/share/man/man1/cksum.1.gz
missing     /usr/share/man/man1/comm.1.gz
missing     /usr/share/man/man1/cp.1.gz
missing     /usr/share/man/man1/csplit.1.gz
missing     /usr/share/man/man1/cut.1.gz
missing     /usr/share/man/man1/date.1.gz
missing     /usr/share/man/man1/dd.1.gz
missing     /usr/share/man/man1/df.1.gz
missing     /usr/share/man/man1/dir.1.gz
missing     /usr/share/man/man1/dircolors.1.gz
missing     /usr/share/man/man1/dirname.1.gz
missing     /usr/share/man/man1/du.1.gz
missing     /usr/share/man/man1/echo.1.gz
missing     /usr/share/man/man1/env.1.gz
missing     /usr/share/man/man1/expand.1.gz
missing     /usr/share/man/man1/expr.1.gz
missing     /usr/share/man/man1/factor.1.gz
missing     /usr/share/man/man1/false.1.gz
missing     /usr/share/man/man1/fmt.1.gz
missing     /usr/share/man/man1/fold.1.gz
missing     /usr/share/man/man1/groups.1.gz
missing     /usr/share/man/man1/head.1.gz
missing     /usr/share/man/man1/hostid.1.gz
missing     /usr/share/man/man1/id.1.gz
missing     /usr/share/man/man1/install.1.gz
missing     /usr/share/man/man1/join.1.gz
missing     /usr/share/man/man1/link.1.gz
missing     /usr/share/man/man1/ln.1.gz
missing     /usr/share/man/man1/logname.1.gz
missing     /usr/share/man/man1/ls.1.gz
missing     /usr/share/man/man1/md5sum.1.gz
missing     /usr/share/man/man1/mkdir.1.gz
missing     /usr/share/man/man1/mkfifo.1.gz
missing     /usr/share/man/man1/mknod.1.gz
missing     /usr/share/man/man1/mktemp.1.gz
missing     /usr/share/man/man1/mv.1.gz
missing     /usr/share/man/man1/nice.1.gz
missing     /usr/share/man/man1/nl.1.gz
missing     /usr/share/man/man1/nohup.1.gz
missing     /usr/share/man/man1/nproc.1.gz
missing     /usr/share/man/man1/numfmt.1.gz
missing     /usr/share/man/man1/od.1.gz
missing     /usr/share/man/man1/paste.1.gz
missing     /usr/share/man/man1/pathchk.1.gz
missing     /usr/share/man/man1/pinky.1.gz
missing     /usr/share/man/man1/pr.1.gz
missing     /usr/share/man/man1/printenv.1.gz
missing     /usr/share/man/man1/printf.1.gz
missing     /usr/share/man/man1/ptx.1.gz
missing     /usr/share/man/man1/pwd.1.gz
missing     /usr/share/man/man1/readlink.1.gz
missing     /usr/share/man/man1/realpath.1.gz
missing     /usr/share/man/man1/rm.1.gz
missing     /usr/share/man/man1/rmdir.1.gz
missing     /usr/share/man/man1/runcon.1.gz
missing     /usr/share/man/man1/seq.1.gz
missing     /usr/share/man/man1/sha1sum.1.gz
missing     /usr/share/man/man1/sha224sum.1.gz
missing     /usr/share/man/man1/sha256sum.1.gz
missing     /usr/share/man/man1/sha384sum.1.gz
missing     /usr/share/man/man1/sha512sum.1.gz
missing     /usr/share/man/man1/shred.1.gz
missing     /usr/share/man/man1/shuf.1.gz
missing     /usr/share/man/man1/sleep.1.gz
missing     /usr/share/man/man1/sort.1.gz
missing     /usr/share/man/man1/split.1.gz
missing     /usr/share/man/man1/stat.1.gz
missing     /usr/share/man/man1/stdbuf.1.gz
missing     /usr/share/man/man1/stty.1.gz
missing     /usr/share/man/man1/sum.1.gz
missing     /usr/share/man/man1/sync.1.gz
missing     /usr/share/man/man1/tac.1.gz
missing     /usr/share/man/man1/tail.1.gz
missing     /usr/share/man/man1/tee.1.gz
missing     /usr/share/man/man1/test.1.gz
missing     /usr/share/man/man1/timeout.1.gz
missing     /usr/share/man/man1/touch.1.gz
missing     /usr/share/man/man1/tr.1.gz
missing     /usr/share/man/man1/true.1.gz
missing     /usr/share/man/man1/truncate.1.gz
missing     /usr/share/man/man1/tsort.1.gz
missing     /usr/share/man/man1/tty.1.gz
missing     /usr/share/man/man1/uname.1.gz
missing     /usr/share/man/man1/unexpand.1.gz
missing     /usr/share/man/man1/uniq.1.gz
missing     /usr/share/man/man1/unlink.1.gz
missing     /usr/share/man/man1/users.1.gz
missing     /usr/share/man/man1/vdir.1.gz
missing     /usr/share/man/man1/wc.1.gz
missing     /usr/share/man/man1/who.1.gz
missing     /usr/share/man/man1/whoami.1.gz
missing     /usr/share/man/man1/yes.1.gz
missing     /usr/share/man/man8
missing     /usr/share/man/man8/chroot.8.gz
missing     /usr/share/locale/af/LC_TIME/coreutils.mo
missing     /usr/share/locale/be/LC_TIME/coreutils.mo
missing     /usr/share/locale/bg/LC_TIME/coreutils.mo
missing     /usr/share/locale/ca/LC_TIME/coreutils.mo
missing     /usr/share/locale/cs/LC_TIME/coreutils.mo
missing     /usr/share/locale/da/LC_TIME/coreutils.mo
missing     /usr/share/locale/de/LC_TIME/coreutils.mo
missing     /usr/share/locale/el/LC_TIME/coreutils.mo
missing     /usr/share/locale/eo/LC_TIME/coreutils.mo
missing     /usr/share/locale/es/LC_TIME/coreutils.mo
missing     /usr/share/locale/et/LC_TIME/coreutils.mo
missing     /usr/share/locale/eu/LC_TIME/coreutils.mo
missing     /usr/share/locale/fi/LC_TIME/coreutils.mo
missing     /usr/share/locale/fr/LC_TIME/coreutils.mo
missing     /usr/share/locale/ga/LC_TIME/coreutils.mo
missing     /usr/share/locale/gl/LC_TIME/coreutils.mo
missing     /usr/share/locale/hr/LC_TIME/coreutils.mo
missing     /usr/share/locale/hu/LC_TIME/coreutils.mo
missing     /usr/share/locale/ia/LC_TIME/coreutils.mo
missing     /usr/share/locale/id/LC_TIME/coreutils.mo
missing     /usr/share/locale/it/LC_TIME/coreutils.mo
missing     /usr/share/locale/ja/LC_TIME/coreutils.mo
missing     /usr/share/locale/kk/LC_TIME/coreutils.mo
missing     /usr/share/locale/ko/LC_TIME/coreutils.mo
missing     /usr/share/locale/lg/LC_TIME/coreutils.mo
missing     /usr/share/locale/lt/LC_TIME/coreutils.mo
missing     /usr/share/locale/ms/LC_TIME/coreutils.mo
missing     /usr/share/locale/nb/LC_TIME/coreutils.mo
missing     /usr/share/locale/nl/LC_TIME/coreutils.mo
missing     /usr/share/locale/pl/LC_TIME/coreutils.mo
missing     /usr/share/locale/pt/LC_TIME/coreutils.mo
missing     /usr/share/locale/pt_BR/LC_TIME/coreutils.mo
missing     /usr/share/locale/ro/LC_TIME/coreutils.mo
missing     /usr/share/locale/ru/LC_TIME/coreutils.mo
missing     /usr/share/locale/sk/LC_TIME/coreutils.mo
missing     /usr/share/locale/sl/LC_TIME/coreutils.mo
missing     /usr/share/locale/sr/LC_TIME/coreutils.mo
missing     /usr/share/locale/sv/LC_TIME/coreutils.mo
missing     /usr/share/locale/tr/LC_TIME/coreutils.mo
missing     /usr/share/locale/uk/LC_TIME/coreutils.mo
missing     /usr/share/locale/vi/LC_TIME/coreutils.mo
missing     /usr/share/locale/zh_CN/LC_TIME/coreutils.mo
missing     /usr/share/locale/zh_TW/LC_TIME/coreutils.mo
missing     /usr/share/man/man1/[.1.gz
missing     /usr/share/man/man1/md5sum.textutils.1.gz
exit=0
/.
/bin
/bin/cat
-rw-r--r-- 1 nobody nogroup 12298 Aug 25 18:12 /var/lib/dpkg/info/coreutils.md5sums
220
```

What it proves: the check compares today's files against a list the package manager wrote at install time, it reports differences rather than danger, and the exit code is 0 even when it found some  
What differs on your machine: the files it reports, and whether it reports any  

</details>
