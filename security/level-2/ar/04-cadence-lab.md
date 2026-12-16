# معمل الفصل 4: فحص بتعمله تاني مش فحص عملته مرة

الفصل: [04-cadence.md](04-cadence.md)  

ده معمل الفصل الرابع لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تكتب سكربت أربع سطور بيسجل تلات أرقام مع التاريخ  
وتشغله مرتين وتقارن السجلين  
وتشوف المقارنة النضيفة شكلها إيه عشان الوسخة تبان بعدين  

## اللي محتاجه

لينكس ومعاه `sh` و `date` و `ss` و `find` و `diff`  
وما فيش حاجة محتاجة root  

## الخطوات

1 اكتب الفحص

```
cat > /tmp/lab/check.sh <<'EOS'
#!/bin/sh
day=$(date -u +%Y-%m-%d)
listeners=$(ss -ltn | grep -c LISTEN)
suid=$(find / -perm -4000 -type f 2>/dev/null | wc -l)
echo "$day listeners=$listeners suid=$suid"
EOS
chmod +x /tmp/lab/check.sh
```

2 شغله واقرا سجل إيه

```
/tmp/lab/check.sh
```

3 شغله تاني الشهر الجاي وقارن السجلين

```
/tmp/lab/check.sh > /tmp/lab/r1.txt
/tmp/lab/check.sh > /tmp/lab/r2.txt
diff /tmp/lab/r1.txt /tmp/lab/r2.txt
echo "diff exit=$?"
```

## علامة النجاح

الخطوة التانية بتطبع سطر واحد فيه التاريخ والعددين  
والتالتة ما بتطبعش حاجة من `diff` وبتطلع بكود `0` لأن السجلين متطابقين تماماً  

والسكوت ده هو خط الأساس الشهر الجاي سطر من `diff` معناه إن رقم من التلاتة اتحرك وهيكون عندك السطر القديم جنبه  
ولو التشغيلتين عندك اختلفوا يبقى حاجة على الجهاز اتغيرت بينهم وده بالظبط اللي الفحص موجود عشانه ويستاهل تلاحقه قبل ما تتجاهله  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
/tmp/lab/check.sh
/tmp/lab/check.sh > /tmp/lab/r1.txt; /tmp/lab/check.sh > /tmp/lab/r2.txt; cat /tmp/lab/r1.txt; diff /tmp/lab/r1.txt /tmp/lab/r2.txt; echo "diff exit=$?"
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
2026-12-16 listeners=1 suid=17
diff exit=0
```

اللي بتثبته إن الفحص رقم مسجل بتاريخه وإن المقارنة أمر مش ذاكرة وإن الـ diff الفاضي هو الجواب الكويس  
واللي بيختلف عندك الأعداد والتاريخ  

</details>
