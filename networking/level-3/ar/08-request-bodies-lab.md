# معمل الفصل 8: اللي الـ POST بيشيله والجسم بينتهي فين

الفصل: [08-request-bodies.md](08-request-bodies.md)  

ده معمل الفصل التامن لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تبعت POST على سامع من عندك وتقرا الجسم زي ما وصل ومعاه الترويستين اللي بيقولوا للسيرفر يقراه إزاي  

## اللي محتاجه

لينكس ومعاه `nc` و `curl` و `cat`  
وما فيش حاجة محتاجة root  

## الخطوات

1 اسمع وابعت فورم للسامع

```
timeout 5 nc -l -p 8042 > /tmp/lab/req2.txt &
sleep 1
curl -s -o /dev/null -m 3 -d 'user=ahmed&role=student' http://127.0.0.1:8042/login
sleep 1
```

2 اقرا الطلب بالترويسات والجسم

```
cat /tmp/lab/req2.txt | head -8
```

3 اقرا الترويستين اللي بيوصفوا الجسم

```
grep -iE 'content-length|content-type' /tmp/lab/req2.txt
```

## علامة النجاح

الخطوة التانية بتطبع سطر الطلب `POST /login HTTP/1.1` وبعده `Host` وبعده `Content-Length: 23` وبعده `Content-Type` بقيمة `application/x-www-form-urlencoded` وبعدهم سطر فاضي وبعده الجسم  
والتالتة بتطبع نفس الترويستين لوحدهم  

والسطر الفاضي بيفصل الترويسات عن الجسم و`Content-Length` هو اللي السيرفر بيعرف بيه الجسم بينتهي فين  
و23 هو طول `user=ahmed&role=student` بالظبط ولو الرقم والجسم ما اتفقوش السيرفر بيستنى أو بيقطع وده نوع بج مشهور يستاهل تعرفه  
ولو بعت ملف بـ `--data-binary @file` بيتغير `Content-Type` والطول بيكبر والاتنين لسه مقروءين في نفس الترويستين  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

<!-- labcheck: needs-network -->

<!-- labcheck: needs /tmp/lab -->

الناتج ده بيعتمد على حالة الفصل اللي قبله عملها و الخطوات فوق بتفترض إنها موجودة

```
timeout 5 nc -l -p 8042 > /tmp/lab/req2.txt &
sleep 1
curl -s -o /dev/null -m 3 -d 'user=ahmed&role=student' http://127.0.0.1:8042/login
sleep 1
cat /tmp/lab/req2.txt | head -8
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
POST /login HTTP/1.1
Host: 127.0.0.1:8042
User-Agent: curl/7.81.0
Accept: */*
Content-Length: 23
Content-Type: application/x-www-form-urlencoded

user=ahmed&role=student
```

اللي بتثبته إن الجسم بايتات بعد سطر فاضي وإن طوله ونوعه متقالين في ترويسات وإن الطلب كله نص مقروء على منفذك انت  
واللي بيختلف عندك إصدار العميل في `User-Agent` والمنفذ  

</details>
