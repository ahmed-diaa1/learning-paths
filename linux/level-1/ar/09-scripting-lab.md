# معمل الفصل 9: سكربت بيشتغل مرة وبيغلط في المرة التانية

الفصل: [09-scripting.md](09-scripting.md)  

ده معمل الفصل التاسع لوحده  
مش محتاج الفصول اللي بعده  
الوقت المتوقع تلتمنية  

## اللي هتعمله

تكتب سكربت أربع سطور بياخد argument واحد  
وتشغله تلات طرق بالـ argument الصح وبملف مش موجود ومن غير argument خالص  
وتقرا كود الخروج كل مرة لأن الكود ده هو اللي cron وكل برنامج تاني بيشوفه  

## اللي محتاجه

لينكس ومعاه `sh` و `chmod` و `printf` و `wc` و `date`  
وما فيش حاجة محتاجة root  

## الخطوات

1 اكتب السكربت

```
mkdir -p /tmp/lab/scripts
cd /tmp/lab/scripts
cat > count.sh <<'EOS'
#!/bin/sh
set -u
file=$1
if [ ! -f "$file" ]; then
  echo "no such file: $file" >&2
  exit 2
fi
wc -l < "$file"
EOS
chmod +x count.sh
```

2 شغله على السجل اللي بنيته في الفصل التامن

```
./count.sh /tmp/lab/access.log
echo "exit=$?"
```

3 شغله على ملف مش موجود

```
./count.sh /tmp/lab/missing.log
echo "exit=$?"
```

4 شغله من غير argument خالص

```
./count.sh
echo "exit=$?"
```

5 اسأل الجهاز ده يقدر يجدول حاجة أصلاً ولا لأ

```
crontab -l
echo "exit=$?"
```

6 شوف جدولة بتحصل من غير cron عشان الشكل ما يبقاش كلام نظري

```
printf '#!/bin/sh\nfor i in 1 2 3; do date "+%%H:%%M:%%S" >> /tmp/lab/beat.log; sleep 2; done\n' > /tmp/lab/beat.sh
sh /tmp/lab/beat.sh &
sleep 7
cat /tmp/lab/beat.log
```

## علامة النجاح

الخطوة التانية بتطبع `500` وبعدها `exit=0`  
والتالتة بتطبع الرسالة على مسار الأخطاء وبعدها `exit=2`  
والرابعة بتطبع سطر من الـ shell بيقول إن الـ parameter مش متحطوط بسبب `set -u` وبعدها `exit=2`  
والخامسة بتطبع جدول cron لو cron متثبت وعلى جهاز من غيره الـ shell بيقول إن الأمر مش موجود وكود الخروج `127`  
والسادسة بتطبع تلات توقيتات بينهم ثانيتين  

على الجهاز اللي شغّلت عليه `crontab` مش متثبت فالخطوة الخامسة طبعت سطر الأمر المش موجود و`127`  
وعشان كده ما بحطش جدول cron متخيل  
وشكل السطر في الفصل وعلى جهازك `crontab -e` بيفتح محرر فيه السطر ده  

ولو الخطوة التالتة طلعت بكود `0` يبقى السكربت ما بيوقفش على ملف مش موجود والفحص اللي في أوله هو اللي بيعمل كده  
ولو الخطوة الرابعة ما طبعتش خطأ الـ parameter يبقى الـ shell مش بيشغل السكربت بـ `sh` زي ما هو مكتوب  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

<!-- labcheck: volatile -->

<!-- labcheck: needs /tmp/lab -->

الناتج ده بيعتمد على حالة الفصل اللي قبله عملها و الخطوات فوق بتفترض إنها موجودة

```
./count.sh /tmp/lab/access.log; echo "exit=$?"
./count.sh /tmp/lab/missing.log; echo "exit=$?"
./count.sh; echo "exit=$?"
sh /tmp/lab/beat.sh & sleep 7; cat /tmp/lab/beat.log
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
no such file: /tmp/lab/access.log
exit=2
no such file: /tmp/lab/missing.log
exit=2
./count.sh: 3: 1: parameter not set
exit=2
```

والجدولة اللي اشتغلت من غير cron

```
19:30:16
19:30:18
19:30:20
19:30:23
19:30:25
19:30:27
```

اللي بتثبته إن كود الخروج هو جواب السكربت لللي ناداه وإن الـ argument الغايب فشل انت اخترت تكشفه وإن الجدولة مجرد ساعة بتشغل نفس السكربت تاني  
واللي بيختلف عندك التوقيتات وهل `crontab` موجود أصلاً  

</details>
