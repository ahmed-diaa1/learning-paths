# معمل الفصل 10: العملية بتسيب إيه وراها لما تخلص

الفصل: [10-signals-and-exit-codes.md](10-signals-and-exit-codes.md)  

ده معمل الفصل العاشر لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تقرا قائمة الإشارات  
وتمسك واحدة في سكربت وترد عليها بأدب  
وبعدها تقرا الأرقام اللي عملية مقتولة بتسيبها والرقم اللي خروج نضيف بيسيبه  

## اللي محتاجه

لينكس ومعاه `kill` و `sh` و `wait`  
وما فيش حاجة محتاجة root  

## الخطوات

1 اقرا الإشارات اللي الجهاز عارفها

```
kill -l | head -3
```

2 اكتب سكربت بيمسك إشارة الإنهاء

```
printf '#!/bin/sh\ntrap "echo caught TERM; exit 0" TERM\nsleep 5 &\nwait\n' > /tmp/lab/trap.sh
sh /tmp/lab/trap.sh &
T=$!
sleep 1
kill -TERM $T
wait $T
echo "exit=$?"
```

3 قارن بعملية بتتقتل من غير ما تقدر تمسك حاجة

```
sh -c 'sleep 30 & p=$!; kill -9 "$p"; wait "$p"; echo "exit=$?"'
```

## علامة النجاح

الخطوة الأولى بتطبع القائمة المرقمة لأسماء الإشارات كذا واحدة في السطر  
والتانية بتطبع `caught TERM` وبعدها `exit=0` لأن السكربت اختار نهايته بنفسه  
والتالتة بتطبع `exit=137` وهو 128 زايد 9 رقم الإشارة اللي ما ينفعش تتمسك  

ولو الخطوة التانية ما طبعتش `caught TERM` يبقى الإشارة وصلت قبل ما الـ trap يتحط وزود وقت النوم قبل القتل  
ولو الخطوة التالتة طبعت `143` يبقى الإشارة كانت 15 مش 9 والقاعدة 128 زايد رقم الإشارة في الحالتين  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

<!-- labcheck: not-reproducible -->

<!-- labcheck: needs /tmp/lab -->

الناتج ده بيعتمد على حالة الفصل اللي قبله عملها و الخطوات فوق بتفترض إنها موجودة

```
kill -l | head -3
printf '#!/bin/sh\ntrap "echo caught TERM; exit 0" TERM\nsleep 5 &\nwait\n' > /tmp/lab/trap.sh
sh /tmp/lab/trap.sh & T=$!; sleep 1; kill -TERM $T; wait $T; echo "exit=$?"
sh -c 'sleep 30 & p=$!; kill -9 "$p"; wait "$p"; echo "exit=$?"'
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

الناتج ده بيعتمد على حالة الفصل اللي قبله عملها و الخطوات فوق بتفترض إنها موجودة

```
 1) SIGHUP	 2) SIGINT	 3) SIGQUIT	 4) SIGILL	 5) SIGTRAP
 6) SIGABRT	 7) SIGBUS	 8) SIGFPE	 9) SIGKILL	10) SIGUSR1
11) SIGSEGV	12) SIGUSR2	13) SIGPIPE	14) SIGALRM	15) SIGTERM
caught TERM
exit=0
Killed
exit=137
```

اللي بتثبته إن الإشارة رقم واسم وإن العملية تقدر ترد على بعضها ومحدش يقدر يرد على 9 وإن كود الخروج بيقول لللي نادى أنهي واحدة حصلت  
واللي بيختلف عندك قائمة الإشارات لو نواتك مختلفة وما فيش حاجة تانية  

</details>
