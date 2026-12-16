# معمل الفصل 2: اوصل للحد بإيدك

الفصل: [02-open-file-limit.md](02-open-file-limit.md)  

ده معمل الفصل التاني لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تقرا الحد اللين والحد الصلب للملفات المفتوحة  
وبعدها تفتح ملفات في حلقة لحد ما الجهاز يرفض وتقرا الرفض  
وتلاحظ أنهي رقم في رسالة الخطأ بيطابق أنهي حد  

## اللي محتاجه

لينكس ومعاه `ulimit` و `python3`  
وما فيش حاجة محتاجة root  

## الخطوات

1 اقرا الحدين

```
ulimit -n
ulimit -Hn
```

2 اقرا نفس الاتنين من جوه برنامج

```
python3 -c "import resource; print(resource.getrlimit(resource.RLIMIT_NOFILE))"
```

3 افتح لحد ما يرفض

```
python3 - <<'EOS'
import os
opened = []
try:
    for i in range(2000):
        opened.append(os.open("/dev/null", os.O_RDONLY))
except OSError as e:
    print("failed at", len(opened), ":", e)
EOS
```

## علامة النجاح

الخطوة الأولى بتطبع رقمين اللين الأول  
والتانية بتطبع نفس الاتنين كزوج بين قوسين  
والتالتة بتطبع العدد اللي وصلته ورسالة فيها `Too many open files`  

والعدد أقل شوية من الحد اللين لأن الـ shell والمفسر ماسكين تلات واصفات قبل ما الحلقة تبدأ  
ولو الخطوة التالتة وصلت 2000 من غير فشل يبقى حدك اللين أعلى من كده والصح تزود عدد الحلقة مش تغير الأمر  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
ulimit -n; ulimit -Hn
python3 -c "import resource; print(resource.getrlimit(resource.RLIMIT_NOFILE))"
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
1024
4096
(1024, 4096)
failed at 1020 : [Errno 24] Too many open files: '/dev/null'
```

اللي بتثبته إن الحد رقم العملية تقدر تقراه قبل ما تخبط فيه وإن الحد اللين هو اللي بيوقفك والصلب هو السقف اللي ينفع ترفع اللين ليه  
واللي بيختلف عندك الرقمين  

</details>
