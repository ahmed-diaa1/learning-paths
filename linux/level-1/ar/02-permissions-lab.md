# معمل الفصل 2: مين مسموح له يفتح الملف ده

الفصل: [02-permissions.md](02-permissions.md)  

ده معمل الفصل التاني لوحده  
مش محتاج الفصول اللي بعده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تكتب ملف واحد وتمرره على تلات مجموعات صلاحيات  
وتقرا الرقم بالثماني والحروف جنب بعض  
وتقفل مجلد على نفسك وتشوف الرفض  

## اللي محتاجه

لينكس ومعاه `chmod` و `stat` و `umask` و `mkdir` و `touch`  
وما فيش حاجة محتاجة root  

## الخطوات

1 اعمل مجلد الشغل والملف

```
mkdir -p /tmp/lab/perm
cd /tmp/lab/perm
printf 'x\n' > note.txt
```

2 خليه للمالك بس واقرا اللي اتخزن

```
chmod 600 note.txt
stat -c '%a %A %n' note.txt
```

3 افتحه للكل للقراية

```
chmod 644 note.txt
stat -c '%a %A %n' note.txt
```

4 اقفل مجلد على نفسك

```
mkdir secret
chmod 700 secret
stat -c '%a %A %n' secret
chmod 000 secret
ls secret
echo "exit=$?"
chmod 700 secret
```

5 اقرا الـ umask اللي بيحدد الملف الجديد بيبدأ بإيه

```
umask
touch fresh.txt
stat -c '%a %A %n' fresh.txt
```

## علامة النجاح

الخطوة التانية بتطبع `600` و `-rw-------`  
والخطوة التالتة بتطبع `644` و `-rw-r--r--`  
والرابعة بتطبع `700` و `drwx------` وبعدها `ls` بيرفض ويطلع كود الخروج `2`  
 والخامسة بتطبع `0022` والملف الجديد بيطلع `644`  

لو الخطوة الخامسة طلعت umask مختلف يبقى ملفك هيطلع برقم مختلف وده الـ umask شغال مش غلط  

ولو `ls secret` نجح والمجلد `000`  
يبقى انت root وroot بيتجاهل البتات دي وده بالظبط سبب إن الفصل الرابع عن root  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
cd /tmp/lab/perm && chmod 600 note.txt && stat -c '%a %A %n' note.txt && chmod 644 note.txt && stat -c '%a %A %n' note.txt
mkdir -p secret && chmod 000 secret && ls secret; echo "exit=$?"; chmod 700 secret
umask && touch fresh.txt && stat -c '%a %A %n' fresh.txt
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
600 -rw------- note.txt
644 -rw-r--r-- note.txt
ls: cannot open directory 'secret': Permission denied
exit=2
0022
644 -rw-r--r-- fresh.txt
```

اللي بتثبته إن الرقم والحروف نفس الحقيقة مكتوبة مرتين وإن بت التنفيذ على المجلد هي اللي بتخليك تدخله وإن الملف الجديد ما بيتولدش مقفول  
واللي بيختلف عندك الـ umask لو غيرته واسم الملف  

</details>
