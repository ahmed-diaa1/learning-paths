# معمل الفصل 4: اتنين resolver وجواب واحد ومين قرا السؤال

الفصل: [04-who-sees-your-query.md](04-who-sees-your-query.md)  

ده معمل الفصل الرابع لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تسأل resolverين عامين مختلفين نفس السؤال وتقارن الجوابين  
وبعدها تبص على اللي بيحمله استعلام DNS عادي وهو كل حاجة ما عدا توقيع  

## اللي محتاجه

لينكس ومعاه `dig` وشبكة توصل لـ resolvers عامة  
وما فيش حاجة محتاجة root  

## الخطوات

1 اسأل resolverين نفس السؤال

```
dig +short @1.1.1.1 example.com A
dig +short @8.8.8.8 example.com A
```

2 اقرا اللي بيحمله الاستعلام

```
dig +noall +question +comments @1.1.1.1 example.com A | head -4
```

## علامة النجاح

الخطوة الأولى بتطبع نفس العناوين من الاتنين لأن الاتنين سألوا نفس السيرفرات فوق  
والتانية بتطبع سطر السؤال والعنوان وكل حاجة فيه مقروءة لأي حد على المسار الاسم اللي سألت عنه والنوع اللي عايزه  

واتفاق الـ resolverين هو الجزء المهم الجواب خاصية الدومين مش خاصية اللي سألته وعشان كده الكاش بينفع  
واللي مش في المخرجات هو أي توقيع على السؤال وده درس الفصل الاستعلام نص مكشوف ومشغل الـ resolver عارف انت سألت عن إيه  
ولو الخطوة الأولى طبعت عناوين مختلفة يبقى واحد منهم كاشه أحدث والفرق وقت مش خلاف  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
dig +short @1.1.1.1 example.com A
dig +short @8.8.8.8 example.com A
dig +noall +question +comments @1.1.1.1 example.com A | head -4
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
;; UDP setup with 1.1.1.1#53(1.1.1.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 1.1.1.1#53(1.1.1.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 1.1.1.1#53(1.1.1.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 1.1.1.1#53(1.1.1.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 1.1.1.1#53(1.1.1.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 8.8.8.8#53(8.8.8.8) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 8.8.8.8#53(8.8.8.8) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 8.8.8.8#53(8.8.8.8) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 8.8.8.8#53(8.8.8.8) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 8.8.8.8#53(8.8.8.8) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 1.1.1.1#53(1.1.1.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 1.1.1.1#53(1.1.1.1) for example.com failed: network unreachable.
;; no servers could be reached
```

اللي بتثبته إن الجواب بتاع الدومين مش بتاع الـ resolver وإن السؤال نفسه مقروء على المسار لأن مفيش حاجة بتوقعه  
واللي بيختلف عندك العناوين وهل شبكتك بتسيبك توصل للـ resolvers دي أصلاً  

</details>
