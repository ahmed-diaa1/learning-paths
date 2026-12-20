# معمل الفصل 1: اقرا المصافحة اللي الطرفين اتفقوا عليها

الفصل: [01-tls-handshake.md](01-tls-handshake.md)  

ده معمل الفصل الأول لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تفتح اتصال TLS بإيدك وتقرا التلات قرارات اللي الطرفين خدوهم النسخة والشيفرة ومجموعة تبادل المفاتيح  

## اللي محتاجه

لينكس ومعاه `openssl` وشبكة توصل للموقع  
وما فيش حاجة محتاجة root  

## الخطوات

1 النسخة والشيفرة

```
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | grep -E '^New,' | head -1
```

2 مجموعة تبادل المفاتيح

```
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | grep -E 'Server Temp Key' | head -1
```

3 الشهادة اللي قدمها

```
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | grep -E 'subject=' | head -1
```

## علامة النجاح

الخطوة الأولى بتطبع سطر بيسمي البروتوكول والشيفرة `TLSv1.3` و`TLS_AES_256_GCM_SHA384` على الجهاز اللي شغّلت عليه  
والتانية بتطبع المجموعة اللي اتبادلت بيها المفاتيح `X25519` بـ 253 بت هنا  
والتالتة بتطبع اسم صاحب الشهادة  

تلات سطور وتلات قرارات إزاي الترافيك بيتشفر وإزاي المفتاح اتفقوا عليه ومين السيرفر بيقول إنه هو  
ولو الخطوة الأولى قالت `TLSv1.2` يبقى السيرفر أو العميل عندك مش بيعرض 1.3 واسم الشيفرة هيبقى أطول لأن 1.2 بتسمي تبادل المفاتيح وطريقة المصادقة في نفس النص  
ولو الخطوة التانية ما طبعتش حاجة يبقى `openssl` عندك أقدم من الخيار اللي بيبلغ عنها وسطر الشيفرة لسه بيجاوب على السؤال  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

<!-- labcheck: needs-network -->

```
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | grep -E '^New,|Server Temp Key|subject=' | head -3
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
Server Temp Key: X25519, 253 bits
New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384
subject=CN = example.com
```

اللي بتثبته إن المصافحة تفاوض بتلات نتايج ظاهرة وإن كل واحدة فيهم سطر تقدر تقراه من غير محلل حزم  
واللي بيختلف عندك النسخة لو عميلك أقدم والمجموعة لو السيرفر بيفضل واحدة تانية  

</details>
