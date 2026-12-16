# معمل الفصل 6: نفس الصفحة بحجمين

الفصل: [06-compression-and-cache.md](06-compression-and-cache.md)  

ده معمل الفصل السادس لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تنزل صفحة واحدة مرتين مرة زي ما بتيجي ومرة وانت طالب ضغط وتقارن البايتات  
وبعدها تقرا الترويسة اللي بتقول إن البايتات اتضغطت والترويسة اللي بتقول تتخزن قد إيه  

## اللي محتاجه

لينكس ومعاه `curl`  
وما فيش حاجة محتاجة root  

## الخطوات

1 الحجم زي ما بييجي

```
curl -s -o /dev/null -w 'plain=%{size_download}\n' https://example.com/
```

2 الحجم وانت طالب ضغط

```
curl -s --compressed -o /dev/null -w 'compressed=%{size_download}\n' https://example.com/
```

3 الترويسات اللي بتفسر الاتنين

```
curl -sI -H 'Accept-Encoding: gzip' https://example.com | grep -iE 'content-encoding|cache-control|etag' | head -3
```

## علامة النجاح

الخطوة الأولى بتطبع حجم 577 بايت على الجهاز اللي شغّلت عليه  
والتانية بتطبع حجم أصغر لنفس الصفحة 334 هنا  
والتالتة بتطبع `content-encoding: gzip` وأي ترويسات كاش الموقع بيبعتها  

والتوفير هو الهدف من ترويسة الطلب العميل بيقول هو يقدر يفك إيه والسيرفر بيقرر  
وصفحة ما بتصغرش ممكن تكون مضغوطة أصلاً أو السيرفر ما بيضغطش النوع ده خالص  
ولو الخطوة التانية طبعت نفس حجم الأولى يبقى السيرفر تجاهل الطلب وده يستاهل تعرفه قبل ما تظبط أي حاجة  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
curl -s -o /dev/null -w 'plain=%{size_download}\n' https://example.com/
curl -s --compressed -o /dev/null -w 'compressed=%{size_download}\n' https://example.com/
curl -sI -H 'Accept-Encoding: gzip' https://example.com | grep -iE 'content-encoding|cache-control|etag' | head -3
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
plain=577
compressed=334
content-encoding: gzip
```

اللي بتثبته إن الضغط بيتفاوض عليه في ترويسة وإن بايتات السلك بتتغير والصفحة ما بتتغيرش وإن ترويسات الكاش بتحدد بيحصل إيه في الطلب اللي بعده  
واللي بيختلف عندك الأحجام وأنهي ترويسات كاش الموقع بيبعتها  

</details>
