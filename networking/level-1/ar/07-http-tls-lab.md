# معمل الفصل 7: الاتصال مفتوح واقرا اللي جواه

الفصل: [07-http-tls.md](07-http-tls.md)  

ده معمل الفصل السابع لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تقرا ترويسات الرد لطلب HTTPS واحد من غير ما تنزل الصفحة  
وبعدها تفتح اتصال TLS بإيدك وتقرا الشهادة اللي السيرفر بيقدمها  

## اللي محتاجه

لينكس ومعاه `curl` و `openssl` وشبكة توصل للموقع  
وما فيش حاجة محتاجة root  

## الخطوات

1 اقرا الترويسات بس

```
curl -sI https://example.com | head -5
```

2 اقرا الشهادة اللي السيرفر بيقدمها

```
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | grep -E 'subject=|issuer=|Protocol|Cipher' | head -4
```

3 اقرا أنهي بروتوكول وأنهي شيفرة اتفقوا عليها

```
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | grep -E '^New,|^    Protocol' | head -3
```

## علامة النجاح

الخطوة الأولى بتطبع سطر حالة زي `HTTP/2 200` وبعده ترويسات بأسماء وقيم  
والتانية بتطبع الـ subject والـ issuer والبروتوكول والشيفرة  
والتالتة بتطبع سطر البروتوكول والشيفرة تاني وهو الاتفاق اللي الطرفين عملوه  

وخيار `-servername` هو اللي بيقول للسيرفر انت عايز أنهي اسم ومن غيره سيرفر شايل مواقع كتير ما يعرفش يقدم أنهي شهادة  
ولو الخطوة الأولى فشلت بخطأ شهادة يبقى ده النص التاني من الفصل الاسم في الشهادة مش مطابق أو السلسلة ما اتحققتش و`curl -v` بيوريك أنهي واحدة  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

<!-- labcheck: needs-network -->

```
curl -sI https://example.com | head -5
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | grep -E 'subject=|issuer=|Protocol|Cipher' | head -4
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
HTTP/2 200 
date: Wed, 16 Dec 2026 13:53:09 GMT
content-type: text/html; charset=utf-8
server: cloudflare
last-modified: Thu, 10 Dec 2026 21:00:20 GMT
subject=CN = example.com
issuer=C = US, O = SSL Corporation, CN = Cloudflare TLS Issuing ECC CA 3
New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384
```

اللي بتثبته إن الترويسات نص عادي بعد ما النفق بيقوم وإن الشهادة ادعاء السيرفر عن نفسه وموقعها حد تاني  
واللي بيختلف عندك التاريخ وترويسة السيرفر لو سألت موقع تاني والـ issuer  

</details>
