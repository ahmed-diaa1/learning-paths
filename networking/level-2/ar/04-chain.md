# 4 شهادة بتبان سليمة والسلسلة ناقصة

معمل الفصل: [04-chain-lab.md](04-chain-lab.md)  

## الموقف

أداة بترفض الاتصال بشهادة على جهاز معين  
ونفس الشهادة بتشتغل على جهاز تاني  
والسؤال هل الشهادة غلط ولا السلسلة اللي معاها ناقصة  

## الأمر والمخرجات

```
echo | timeout 10 openssl s_client -connect example.com:443 -servername example.com -showcerts 2>/dev/null | grep -c "BEGIN CERTIFICATE"
```

المخرجات الحقيقية  

```
4
```

## اللي بيثبته واللي ما بيثبتوش

اللي بيثبته  
إن السيرفر بيبعت أربع شهادات  
وإن دي السلسلة اللي مع الشهادة نفسها  

واللي ما بيثبتوش  
ما بيثبتش إن السلسلة كاملة  
السلسلة لازم توصل لجذر موثوق على الجهاز نفسه  
والسيرفر مش بيبعت الجذر في العادة  

ونتيجة التحقق  

```
echo | timeout 10 openssl s_client -connect example.com:443 -servername example.com 2>/dev/null | grep -E "Verify return code|depth=" | head -5
```

المخرجات الحقيقية  

```
Verify return code: 0 (ok)
```

## اللي بيكسره

كود التحقق صفر معناه إن السلسلة اكتملت على الجهاز اللي شغلت عليه  
ولو نفس الأمر اتنفذ على جهاز ناقص فيه شهادة في النص  
هيطلع كود مختلف زي `unable to get local issuer certificate`  

والحالة اللي الأمر بيكدب فيها  
لو الشهادة موقّعة بجذر مش موجود في مخزن الجهاز  
الأداة هتقول فشل والسبب مش الشهادة ولا الاسم  
السبب إن الجهاز مش عارف الجذر  

## تمرين

عدّ الشهادات في السلسلة  
وشوف كود التحقق  
وقول إيه اللي محتاج يكون موجود على الجهاز عشان يعدي  

<details>
<summary>الإجابة</summary>

```
echo | timeout 10 openssl s_client -connect example.com:443 -servername example.com -showcerts 2>/dev/null | grep -c "BEGIN CERTIFICATE"
echo | timeout 10 openssl s_client -connect example.com:443 -servername example.com 2>/dev/null | grep "Verify return code"
```

المخرجات الحقيقية  

```
4
Verify return code: 0 (ok)
```

أربع شهادات وكود صفر  

اللي محتاج يكون على الجهاز هو شهادة الجذر اللي السلسلة بتوصل لها  
والسيرفر مش بيبعتها مع السلسلة  
ولو الجذر مش موجود التحقق بيفشل حتى لو كل حاجة تانية سليمة  

</details>
