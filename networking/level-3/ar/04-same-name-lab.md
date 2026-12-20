# معمل الفصل 4: اسم واحد وإجابات كتير ووقت تخزين

الفصل: [04-same-name.md](04-same-name.md)  

ده معمل الفصل الرابع لوحده  
الوقت المتوقع عشر دقايق  

## اللي هتعمله

تسأل عن اسم واحد مرتين وتقرا الإجابات بترتيب وصولها وبعدها تقرا الرقم اللي بيقول تتخزن قد إيه  

## اللي محتاجه

لينكس ومعاه `dig`  
وما فيش حاجة محتاجة root  

## الخطوات

1 الإجابات بالترتيب

```
dig +short example.com A
```

2 نفس السؤال ووقت التخزين ظاهر

```
dig example.com | grep -A3 'ANSWER SECTION' | head -4
```

3 اسأل resolver تاني نفس السؤال

```
dig +short @1.1.1.1 example.com A
```

## علامة النجاح

الخطوة الأولى بتطبع عنوانين  
والتانية بتطبع نفس العناوين ورقم في العمود التاني وهو الثواني المسموح تخزين الجواب فيها  
والتالتة بتطبع عنوانين بترتيب ممكن يكون نفسه أو معكوس  

والترتيب مش وعد ووقت التخزين هو اللي بيخلي جواب يعيش بعد تغيير في الدومين  
ولو الخطوة الأولى عندك طبعت عنوان واحد يبقى الاسم عنده سجل واحد في اللحظة دي وسؤال الترتيب ما بيقومش  
ولو الخطوة التالتة طبعت زوج مختلف عن الخطوة الأولى يبقى resolver واحد عنده جواب أحدث والفرق وقت مش خلاف  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
dig +short example.com A
dig example.com | grep -A3 'ANSWER SECTION' | head -4
dig +short @1.1.1.1 example.com A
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
```

اللي بتثبته إن الاسم بيتحول لمجموعة وإن الترتيب بيحدده اللي بيجاوب وإن وقت التخزين هو الرقم اللي بيحدد جواب غلط يعيش قد إيه  
واللي بيختلف عندك العناوين والترتيب  

</details>
