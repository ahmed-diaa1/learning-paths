# معمل الفصل 4: السلسلة مش الشهادة بس

الفصل: [04-chain.md](04-chain.md)  

ده معمل الفصل الرابع لوحده  
الوقت المتوقع عشر دقايق  

## اللي هتعمله

تعد الشهادات اللي السيرفر بيبعتها وبعدها تسأل الجهاز قدر يتحقق من السلسلة ولا لأ  
وتقرا الفرق بين شهادة شكلها صح وسلسلة بتتحقق  

## اللي محتاجه

لينكس ومعاه `openssl` وشبكة توصل للموقع  
وما فيش حاجة محتاجة root  

## الخطوات

1 عد اللي السيرفر بيبعته

```
openssl s_client -connect example.com:443 -servername example.com -showcerts </dev/null 2>/dev/null | grep -c 'BEGIN CERTIFICATE'
```

2 اطلب نتيجة التحقق

```
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | grep -E 'Verify return code' | head -1
```

3 بص مين وقّع الشهادة اللي اتقدمت لك

```
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | grep -E 'subject=|issuer=' | head -2
```

## علامة النجاح

الخطوة الأولى بتطبع عدد وأربعة على الجهاز اللي شغّلت عليه ومعناه إن السيرفر بعت سلسلة مش شهادة واحدة  
والتانية بتطبع `Verify return code: 0 (ok)` وهو الجهاز بيقول إنه بنى مسار لجذر بيثق فيه  
والتالتة بتطبع subject و issuer والـ issuer مش هو الـ subject لأن الشهادة وقعها حد تاني  

والسلسلة اللي بتتحقق معناها إن كل شهادة وقعها اللي فوقها وإن اللي في القمة موثوق على جهازك  
ولو الخطوة التانية طلعت كود غير صفر يبقى الرقم بيسمي السبب و`openssl verify` بنفس الشهادات بيوريه أوضح  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

<!-- labcheck: needs-network -->

```
openssl s_client -connect example.com:443 -servername example.com -showcerts </dev/null 2>/dev/null | grep -c 'BEGIN CERTIFICATE'
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | grep -E 'Verify return code' | head -1
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
4
Verify return code: 0 (ok)
```

والاسمين اللي مش زي بعض

```
subject=CN = example.com
issuer=C = US, O = SSL Corporation, CN = Cloudflare TLS Issuing ECC CA 3
```

اللي بتثبته إن الشهادة حلقة واحدة وإن السلسلة هي اللي بتديها معنى وإن التحقق بيعمله جهازك على الجذور اللي بيثق فيها أصلاً  
واللي بيختلف عندك العدد لو السيرفر بيبعت سلسلة تانية والـ issuer  

</details>
