# معمل الفصل 5: مفتوح ومرفوض وساكت من الـ shell لوحده

الفصل: [05-port-check-without-a-scanner.md](05-port-check-without-a-scanner.md)  

ده معمل الفصل الخامس لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تختبر تلات منافذ ومفيش معاك غير تحويل الـ shell نفسه وتقرا تلات أكواد خروج مختلفة  
مفيش ماسح ومفيش أداة تتثبت  

## اللي محتاجه

لينكس ومعاه `bash` و `timeout`  
وما فيش حاجة محتاجة root  

## الخطوات

1 منفذ مفيش حاجة وراه

```
timeout 3 bash -c '</dev/tcp/127.0.0.1/9999'; echo "exit=$?"
```

2 منفذ مفتوح

```
timeout 3 bash -c '</dev/tcp/example.com/443'; echo "exit=$?"
```

3 عنوان ما بيردش أبداً

```
timeout 4 bash -c '</dev/tcp/10.255.255.1/80'; echo "exit=$?"
```

## علامة النجاح

الخطوة الأولى بتطبع رفض وبتطلع بكود `1`  
والتانية ما بتطبعش حاجة وبتطلع بكود `0` وهو الـ shell بيقولك الاتصال قام  
والتالتة بتطلع بكود `124` وهو `timeout` بيقول إنه اضطر يقتل المحاولة  

تلات أكواد وتلات حالات والأداة الوحيدة هي الـ shell  
والتحويل هو الحيلة `bash` بيفتح اتصال TCP عشان يفتح ملف ونجاحه أو فشله هو الجواب  
ولو الخطوة التانية طلعت بكود `1` كمان يبقى الموقع بيرفض المنفذ 443 من شبكتك والكود لسه بيقولك ده رفض مش سكوت  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
timeout 3 bash -c '</dev/tcp/127.0.0.1/9999'; echo "exit=$?"
timeout 3 bash -c '</dev/tcp/example.com/443'; echo "exit=$?"
timeout 4 bash -c '</dev/tcp/10.255.255.1/80'; echo "exit=$?"
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
bash: connect: Connection refused
bash: line 1: /dev/tcp/127.0.0.1/9999: Connection refused
exit=1
bash: line 1: example.com: Temporary failure in name resolution
bash: line 1: /dev/tcp/example.com/443: Invalid argument
exit=1
bash: connect: Network is unreachable
bash: line 1: /dev/tcp/10.255.255.1/80: Network is unreachable
exit=1
```

اللي بتثبته إن التلات حالات بتتفوق من غير أي أداة وإن كود الخروج بيشيل الفرق أوثق من الرسالة  
واللي بيختلف عندك صياغة الرفض وهل المحاولة التالتة مسموح لها تخرج  

</details>
