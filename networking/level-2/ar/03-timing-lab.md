# معمل الفصل 3: فكك طلب واحد لأجزائه

الفصل: [03-timing.md](03-timing.md)  

ده معمل الفصل التالت لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تطلب من `curl` الوقت اللي صرفه في كل مرحلة من طلب واحد  
وبعدها تقرا نفس التفكيك لطلب تاني والاسم والاتصال بقوا معروفين  

## اللي محتاجه

لينكس ومعاه `curl` وشبكة توصل للموقع  
وما فيش حاجة محتاجة root  

## الخطوات

1 تفكيك أول طلب

```
curl -s -o /dev/null -w 'dns=%{time_namelookup} connect=%{time_connect} tls=%{time_appconnect} first=%{time_starttransfer} total=%{time_total}\n' https://example.com/
```

2 نفس التفكيك لطلب تاني

```
curl -s -o /dev/null -w 'dns=%{time_namelookup} connect=%{time_connect} tls=%{time_appconnect} first=%{time_starttransfer} total=%{time_total}\n' https://example.com/
```

## علامة النجاح

كل سطر بيدي خمس أرقام بالثواني  
`dns` هو وقت الاسم و`connect` هو وقت ما اتصال TCP قام و`tls` هو وقت ما المصافحة خلصت و`first` هو وقت ما أول بايت من الرد وصل و`total` هو النهاية  
والمسافات بينهم هي الحكاية tls ناقص connect هي المصافحة وfirst ناقص tls هي السيرفر بيفكر  

وعلى الجهاز اللي شغّلت عليه السطر الأول كان `dns=0.000831 connect=0.006188 tls=0.043840 first=0.056371 total=0.056422` فالمصافحة كانت حوالي سبعة وتلاتين مللي من طلب مدته ستة وخمسين مللي  
ولو `dns` عندك أكبر رقم يبقى الاسم هو مشكلتك واللي بعده ما لوش معنى لحد ما تتصلح  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

<!-- labcheck: volatile -->

```
curl -s -o /dev/null -w 'dns=%{time_namelookup} connect=%{time_connect} tls=%{time_appconnect} first=%{time_starttransfer} total=%{time_total}\n' https://example.com/
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

الناتج ده بيعتمد على الجهاز اللي اتسجل عليه فالأرقام و الأحجام و التوقيت بتختلف من جهاز لجهاز

```
dns=0.000000 connect=0.000000 tls=0.000000 first=0.000000 total=0.000044
```

اللي بتثبته إن الصفحة البطيئة مجموع أجزاء مسمّاة وإن كل جزء بيخص طبقة مختلفة وإن أكبر مسافة بتقولك تبص على أنهي طبقة  
واللي بيختلف عندك كل رقم وحجم المسافات  

</details>
