# معمل الفصل 7: خدمة بتقوم من غير systemd

الفصل: [07-services-without-systemd.md](07-services-without-systemd.md)  

ده معمل الفصل السابع لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تكتب أصغر خدمة موجودة وهي حلقة بتكتب سطر كل ثانية  
وتشغلها منفصلة وتحفظ رقمها في ملف وتتأكد إنها هي العملية اللي انت فاكرها وبعدها توقفها  
وتشوف الضعف الوحيد اللي في أي ملف pid  

## اللي محتاجه

لينكس ومعاه `sh` و `setsid` و `ps` و `kill` و `tr` و `cat`  
وما فيش حاجة محتاجة root  

## الخطوات

1 اكتب الخدمة

```
mkdir -p /tmp/lab
printf '#!/bin/sh\nwhile :; do date "+%%H:%%M:%%S" >> /tmp/lab/svc.log; sleep 1; done\n' > /tmp/lab/svc.sh
```

2 شغلها منفصلة واحفظ الرقم

```
setsid sh /tmp/lab/svc.sh &
echo $! > /tmp/lab/svc.pid
sleep 2
ps -o pid,ppid,cmd -p "$(cat /tmp/lab/svc.pid)"
```

3 اثبت إنها بتكتب

```
head -3 /tmp/lab/svc.log
```

4 قبل ما تقتلها اتأكد إن الرقم لسه بتاع خدمتك

```
tr '\0' ' ' < /proc/$(cat /tmp/lab/svc.pid)/cmdline; echo
```

5 وقفها وبص على اللي فضل

```
kill "$(cat /tmp/lab/svc.pid)"
sleep 1
ps -p "$(cat /tmp/lab/svc.pid)"
echo "exit=$?"
ls /proc/$(cat /tmp/lab/svc.pid)
```

## علامة النجاح

الخطوة التانية بتطبع سطر واحد فيه رقم العملية ورقم أبوها و`sh /tmp/lab/svc.sh`  
والتالتة بتطبع تلات توقيتات بينهم ثانية  
والرابعة بتطبع سطر أوامر العملية وده اللي بتتأكد بيه من ملف pid قبل ما تثق فيه  
والخامسة بتطبع `exit=1` ورسالة إن المجلد مش موجود لأن العملية خلصت  

والدرس في الخطوة الخامسة إن ملف الـ pid بقى قديم ولسه شايل رقم النظام هيديه لبرنامج تاني بعدين  
وعشان كده بتتأكد من الخطوة الرابعة قبل ما تقتل في أي جهاز ما عندوش مدير خدمات يعمل ده بدالك  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

<!-- labcheck: volatile -->

```
setsid sh /tmp/lab/svc.sh &
echo $! > /tmp/lab/svc.pid
sleep 2
ps -o pid,ppid,cmd -p "$(cat /tmp/lab/svc.pid)"
head -3 /tmp/lab/svc.log
tr '\0' ' ' < /proc/$(cat /tmp/lab/svc.pid)/cmdline; echo
kill "$(cat /tmp/lab/svc.pid)"; sleep 1
ps -p "$(cat /tmp/lab/svc.pid)"; echo "exit=$?"
ls /proc/$(cat /tmp/lab/svc.pid)
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

الناتج ده بيعتمد على الجهاز اللي اتسجل عليه فالأرقام و الأحجام و التوقيت بتختلف من جهاز لجهاز

```
    PID    PPID CMD
     23       2 sh /tmp/lab/svc.sh
22:06:06
22:06:07
22:06:08
sh /tmp/lab/svc.sh 
    PID TTY          TIME CMD
exit=1
ls: cannot access '/proc/23': No such file or directory
```

اللي بتثبته إن الخدمة عملية مش محتاجة terminal وإن ملف pid مذكرة لنفسك مش دليل وإن `proc` هو اللي بيتأكد من المذكرة  
واللي بيختلف عندك الأرقام والتوقيتات  

</details>
