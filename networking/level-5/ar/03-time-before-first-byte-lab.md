# معمل الفصل 3: تلات أسئلة وتلات ساعات

الفصل: [03-time-before-first-byte.md](03-time-before-first-byte.md)  

ده معمل الفصل التالت لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تقيس اسم موجود في الكاش ونفس الاسم وهو بيتعمله مشي من الجذر وعنوان ما بيردش أبداً  
تلات انتظارات مختلفة وتلات أسباب مختلفة  

## اللي محتاجه

لينكس ومعاه `dig` و `curl`  
وما فيش حاجة محتاجة root  

## الخطوات

1 جواب من الكاش

```
time dig +short example.com
```

2 نفس الاسم وهو بيتعمله مشي من الجذر

```
time dig +trace example.com > /dev/null
```

3 عنوان ما بيردش أبداً

```
time curl -sS -m 3 http://10.255.255.1/
```

## علامة النجاح

الخطوة الأولى بترجع في كام عشر مللي  
والتانية بتاخد أطول وعلى الجهاز اللي شغّلت عليه كانت 0.089 ثانية مقابل 0.019 لللي من الكاش  
والتالتة بتاخد التلات ثواني اللي سمحت بيها كلها وبعدها بتفشل بـ timeout  

والتلات أرقام تلات أسئلة مختلفة هل الجواب معروف أصلاً وقد إيه السلسلة كلها بتاخد وقد إيه الجهاز بيستنى قبل ما يستسلم  
والرقم التالت مش قياس للسيرفر هو قياس لصبرك انت وعشان كده `-m 3` في الأمر  
ولو الخطوة التانية طلعت أسرع من الأولى يبقى الـ resolver كان بارد والمشي من الجذر سخّنه وشغل الاتنين تاني بترتيب معكوس بيوري ده  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

<!-- labcheck: volatile -->

```
time dig +short example.com
time dig +trace example.com > /dev/null
time curl -sS -m 3 http://10.255.255.1/
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
;; UDP setup with 172.21.0.1#53(172.21.0.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for example.com failed: network unreachable.
;; UDP setup with 1.1.1.1#53(1.1.1.1) for example.com failed: network unreachable.
;; UDP setup with 8.8.8.8#53(8.8.8.8) for example.com failed: network unreachable.
;; no servers could be reached

real	0m0.038s
user	0m0.007s
sys	0m0.000s

real	0m0.042s
user	0m0.007s
sys	0m0.000s
curl: (7) Couldn't connect to server

real	0m0.008s
user	0m0.000s
sys	0m0.004s
```

اللي بتثبته إن الجواب من الكاش والجواب الممشي بيفرقوا بالشغل اللي وراهم وإن الـ timeout بيقيس حدك انت مش الشبكة  
واللي بيختلف عندك التلات أرقام كلهم  

</details>
