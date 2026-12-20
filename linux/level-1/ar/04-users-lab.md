# معمل الفصل 4: انت مين هنا وإيه اللي ما تقدرش تعمله

الفصل: [04-users.md](04-users.md)  

ده معمل الفصل الرابع لوحده  
مش محتاج الفصول اللي بعده  
الوقت المتوقع عشر دقايق  

## اللي هتعمله

تقرا هويتك من تلات أوامر  
وتلاقي أنهي مجموعة شايلة الصلاحية على الجهاز ده  
وتبص على الملف اللي فيه بصمات كلمات السر وتشوف إنك ما تقدرش تفتحه  
وتشوف `sudo` بيرد بإيه لما ما عندوش طريق يديك بيه root  

## اللي محتاجه

لينكس ومعاه `id` و `whoami` و `groups` و `getent` و `ls` و `head` و `sudo`  
وما فيش خطوة محتاجة root وفيه خطوة عن إنك ما عندكش root  

## الخطوات

1 اقرا انت مين

```
id
whoami
groups
```

2 اسأل مين الحسابات اللي في المجموعة اللي شايلة الصلاحية

```
getent group sudo
```

3 بص على الملفين اللي شايلين الحسابات

```
ls -l /etc/passwd /etc/shadow
```

4 حاول تفتح ملف البصمات

```
head -1 /etc/shadow
```

5 اطلب من sudo حاجة بسيطة من غير كلمة مرور

```
sudo -n true
echo "exit=$?"
```

## علامة النجاح

الخطوة الأولى بتطبع سطر `uid=` فيه اسمك بين قوسين وبعده اسمك لوحده وبعده مجموعاتك  
والتانية بتطبع سطر بيبدأ بـ `sudo:` ورقم المجموعة وكتير من الأجهزة بتطلع قائمة الأعضاء بعد آخر نقطتين فاضية لأن العضوية ممكن تبقى في ملف sudoers بدلها  
والتالتة بتوريك `/etc/passwd` مفتوح للكل و`/etc/shadow` مفتوح لـ root ومجموعة shadow بس  
والرابعة بترفض بخطأ صلاحية  
والخامسة بتطلب منك كلمة المرور أو بترفض وكود الخروج مش صفر  

على الجهاز اللي شغّلت عليه الخطوة الخامسة بترفض لأن الحساب ما لوش طريق لـ root خالص والرسالة بتسمي علم no new privileges  
والرسالة دي عن جهازي  
وعندك هتشوف طلب كلمة مرور أو رفض مختلف والاتنين جواب على نفس السؤال وهو إذا كان sudo يقدر يديك root ولا لأ  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
id; whoami; groups; getent group sudo; ls -l /etc/shadow; sudo -n true; echo "exit=$?"
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
uid=1000(sandbox) gid=1000(sandbox) groups=1000(sandbox)
sandbox
sandbox
sudo:x:27:
-rw-r----- 1 nobody nogroup 894 Dec 16 07:20 /etc/shadow
sudo: /etc/sudo.conf is owned by uid 65534, should be 0
sudo: The "no new privileges" flag is set, which prevents sudo from running as root.
sudo: If sudo is running in a container, you may need to adjust the container configuration to disable the flag.
exit=1
```

اللي بتثبته إن هويتك رقم واسم وإن الصلاحية مجموعة وإن ملف البصمات مقفول عليك وإن sudo برنامج ليه قواعد مش سحر  
واللي بيختلف عندك الاسم والأرقام واللي بيقوله sudo  

</details>
