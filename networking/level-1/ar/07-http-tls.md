# 7 اتصال مشفر بيرفض والسبب في الشهادة

معمل الفصل: [07-http-tls-lab.md](07-http-tls-lab.md)  

## الموقف

أداة سطر أوامر بتشتغل على جهاز وبترفض على جهاز تاني  
والرسالة بتقول مشكلة في الشهادة  
والسؤال هل الشهادة غلط ولا الوقت غلط ولا الاسم غلط  

## الأمر والمخرجات

```
echo | timeout 10 openssl s_client -connect example.com:443 -servername example.com -brief
```

المخرجات الحقيقية  

```
CONNECTION ESTABLISHED
Protocol version: TLSv1.3
Ciphersuite: TLS_AES_256_GCM_SHA384
Peer certificate: CN = example.com
Hash used: SHA256
Signature type: ECDSA
Verification: OK
Server Temp Key: X25519, 253 bits
```

## اللي بيثبته واللي ما بيثبتوش

اللي بيثبته  
إن الاتصال اتفتح ووصل لمرحلة التشفير  
وإن النسخة TLSv1.3  
وإن الشهادة اتتحققت والنتيجة `OK`  
وإن الاسم اللي اتبعت في `-servername` طابق اللي في الشهادة  

واللي ما بيثبتوش  
ما بيثبتش إن الطلب اللي بعده هينجح  
وما بيثبتش إن الشهادة دي اللي المتصفح هيشوفها  
التحقق هنا على الشهادة بس مش على السلسلة كلها بكل الثقة اللي في المتصفح  

## اللي بيكسره

النتيجة النتيجة `Verification: OK` بتتحول لخطأ في تلات حالات  
الأولى إن ساعة الجهاز غلط  
الشهادة ليها بداية ونهاية ولو الساعة ورا أو قدام الاتصال بيترفض  

والتانية إن الاسم مش مطابق  
لو الاتصال على عنوان IP والاسم في الشهادة اسم نطاق التحقق بيفشل  

والتالتة إن شهادة في النص مش موجودة على الجهاز  
سلسلة الشهادات لازم تتربط بجذر موثوق وعندك ممكن تكون ناقصة  

## تمرين

اتصل بنفس العنوان مرة من غير اسم ومرة بالاسم  
وقارن النتيجة  
وقول المشكلة كانت في الشهادة ولا في الاسم اللي اتبعت  

<details>
<summary>الإجابة</summary>

```
echo | timeout 10 openssl s_client -connect 104.20.23.154:443 -brief 2>&1 | head -3
echo | timeout 10 openssl s_client -connect 104.20.23.154:443 -servername example.com -brief 2>&1 | head -3
```

المخرجات الحقيقية  

```
80DB5E43A97F0000:error:0A000410:SSL routines:ssl3_read_bytes:sslv3 alert handshake failure:../ssl/record/rec_layer_s3.c:1593:SSL alert number 40
CONNECTION ESTABLISHED
Protocol version: TLSv1.3
Ciphersuite: TLS_AES_256_GCM_SHA384
```

من غير `-servername` المصافحة فشلت ورسالة السيرفر `alert number 40`  
وبالاسم المصافحة نجحت والشهادة اتحققت `OK`  

يعني المشكلة ما كانتش في الشهادة  
هي في إن السيرفر مش عارف يبعت أنهي شهادة  
والاسم اللي في `-servername` هو اللي بيقول له  

</details>
