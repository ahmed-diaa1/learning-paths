# معمل الفصل 5: مفتاح انت بتعمله والوضع اللي بيحميه

الفصل: [05-ssh.md](05-ssh.md)  

ده معمل الفصل الخامس لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تعمل زوج مفاتيح من غير كلمة مرور وتقرا الملفين ووضعهم وتقرا البصمة  
وبعدها تغير وضع المفتاح الخاص وتشوف الأداة بتقول إيه  

## اللي محتاجه

لينكس ومعاه `ssh-keygen` و `ls` و `chmod`  
وما فيش حاجة محتاجة root وما فيش حاجة هنا بتلمس `~/.ssh` الحقيقي  

## الخطوات

1 اعمل زوج مفاتيح في مجلد مؤقت

```
mkdir -p /tmp/lab/ssh && cd /tmp/lab/ssh
ssh-keygen -t ed25519 -f /tmp/lab/ssh/id_test -N '' -C 'lab' 2>&1 | head -4
```

2 اقرا الملفين ووضعهم

```
ls -l /tmp/lab/ssh/id_test /tmp/lab/ssh/id_test.pub
```

3 اقرا البصمة

```
ssh-keygen -l -f /tmp/lab/ssh/id_test.pub
```

4 افتح المفتاح الخاص للكل وشوف مين هيشتكي

```
chmod 644 /tmp/lab/ssh/id_test
ssh-keygen -y -f /tmp/lab/ssh/id_test 2>&1 | head -2
```

## علامة النجاح

الخطوة الأولى بتطبع المسارين اللي كتبهم وسطر البصمة  
والتانية بتوري المفتاح الخاص `-rw-------` والعام `-rw-r--r--`  
والتالتة بتطبع سطر فيه حجم المفتاح والبصمة والتعليق  
والرابعة بتطبع تحذير إن المفتاح الخاص متاح لغيره وبترفض تقراه  

والرفض في الخطوة الرابعة هو الحماية شغالة الأداة بتفحص الوضع قبل ما تستخدم المفتاح  
ولو الخطوة الرابعة لسه بتطبع مفتاح عام يبقى `ssh-keygen` عندك أقدم وما بيفحصش ودي حقيقة تستاهل تعرفها  
والمفتاح من غير كلمة مرور ينفع في معمل وغلط في أي حاجة تهمك وده المقايضة اللي الفصل بيوصفها  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
ssh-keygen -t ed25519 -f /tmp/lab/ssh/id_test -N '' -C 'lab' 2>&1 | head -4
ls -l /tmp/lab/ssh/id_test /tmp/lab/ssh/id_test.pub
ssh-keygen -l -f /tmp/lab/ssh/id_test.pub
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
Generating public/private ed25519 key pair.
Your identification has been saved in /tmp/lab/id_test
Your public key has been saved in /tmp/lab/id_test.pub
The key fingerprint is:
-rw------- 1 sandbox sandbox 387 Dec 16 15:56 /tmp/lab/id_test
-rw-r--r-- 1 sandbox sandbox  85 Dec 16 15:56 /tmp/lab/id_test.pub
256 SHA256:hI3fbn1mN4ojnIAaIY6Jbfrwj9hpfVjOgO0jEMdI+3I lab (ED25519)
```

اللي بتثبته إن المفتاح الخاص هو السر ووضعه هو الوحيد بينه وبين أي حساب تاني على الجهاز وإن العام بيطلع للناس وإن البصمة اسم قصير للنص العام  
واللي بيختلف عندك البصمة والتعليق  

</details>
