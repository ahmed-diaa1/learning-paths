# معمل الفصل 10: اتصال واحد وطلبين

الفصل: [10-connection-reuse.md](10-connection-reuse.md)  

ده معمل الفصل العاشر لوحده  
الوقت المتوقع عشر دقايق  

## اللي هتعمله

تطلب من `curl` عنوانين في أمر واحد وتقرا فتح كام اتصال فعلاً  
وبعدها تقارن وقت الطلب الأول بالتاني  

## اللي محتاجه

لينكس ومعاه `curl` وشبكة توصل للموقع  
وما فيش حاجة محتاجة root  

## الخطوات

1 طلبين في أمر واحد

```
curl -s -o /dev/null -o /dev/null -w 'connects=%{num_connects} total=%{time_total}\n' https://example.com/ https://example.com/
```

2 أمرين منفصلين للمقارنة

```
curl -s -o /dev/null -w 'connects=%{num_connects} total=%{time_total}\n' https://example.com/
curl -s -o /dev/null -w 'connects=%{num_connects} total=%{time_total}\n' https://example.com/
```

## علامة النجاح

الخطوة الأولى بتطبع سطرين والتاني بيوري `connects=0` لأن الاتصال كان مفتوح واتعاد استخدامه  
والتانية بتطبع سطرين الاتنين بيوروا `connects=1` لأن كل أمر بيبدأ من الصفر  

وعلى الجهاز اللي شغّلت عليه الخطوة الأولى طبعت `connects=1 total=0.054270` وبعدها `connects=0 total=0.010288` فالطلب التاني كان أسرع خمس مرات ووفّر المصافحة مش شغل السيرفر  
ولو السطر التاني عندك بيوري `connects=1` كمان يبقى السيرفر أو وسيط قفل الاتصال بعد أول رد وده يستاهل تعرفه قبل ما تظبط أي حاجة  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
curl -s -o /dev/null -o /dev/null -w 'connects=%{num_connects} total=%{time_total}\n' https://example.com/ https://example.com/
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
connects=1 total=0.054270
connects=0 total=0.010288
```

اللي بتثبته إن الاتصال مورد ينفع يتعاد استخدامه وإن المصافحة تكلفة حقيقية بتتدفع مرة وإن عدد الاتصالات الجديدة هو الرقم اللي بيوري هل إعادة الاستخدام حصلت  
واللي بيختلف عندك الأوقات وهل السيرفر بيسيب الاتصال مفتوح  

</details>
