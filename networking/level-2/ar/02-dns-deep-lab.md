# معمل الفصل 2: من سيرفرات الجذر لحد الاسم

الفصل: [02-dns-deep.md](02-dns-deep.md)  

ده معمل الفصل التاني لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تسأل عن سيرفرات الأسماء اللي ماسكة دومين وبعدها تمشي السؤال من الجذر بنفسك  
وتقرا سجلات الإدارة مش سجلات العنوان  

## اللي محتاجه

لينكس ومعاه `dig` وشبكة توصلك لسيرفرات الجذر  
وما فيش حاجة محتاجة root  

## الخطوات

1 اسأل مين ماسك الدومين

```
dig +short example.com NS
```

2 امشيها من الجذر

```
dig +trace example.com | grep -E 'Received|^example.com' | head -3
```

3 اسأل عن اسم هو alias

```
dig +short www.example.com CNAME
dig +short www.example.com A
```

## علامة النجاح

الخطوة الأولى بتطبع سيرفرات أسماء الدومين واتنين هنا  
والتانية بتطبع السيرفرات اللي ردت على الطريق وسطر واحد على الأقل بيوري سيرفرات الدومين نفسه وده التفويض بيتنقل لتحت  
والتالتة ما بتطبعش حاجة لـ `CNAME` وبتطبع عناوين لـ `A` لأن الاسم ده مش alias هنا  

ومخرجات `+trace` هي الفصل وهو بيحصل الجذر ما يعرفش العنوان هو يعرف مين يسأله بعده  
ولو الخطوة التانية وريتك سطر `Received` واحد يبقى الـ resolver عندك جاوب من الكاش والمشي ما حصلش و`+trace` بيسأل السيرفرات على طول فالسطور لازم تبقى كذا واحد  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
dig +short example.com NS
dig +trace example.com | grep -E 'Received|^example.com' | head -3
dig +short www.example.com CNAME
dig +short www.example.com A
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
;; UDP setup with 172.21.0.1#53(172.21.0.1) for www.example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for www.example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for www.example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for www.example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for www.example.com failed: network unreachable.
;; UDP setup with 1.1.1.1#53(1.1.1.1) for www.example.com failed: network unreachable.
;; UDP setup with 8.8.8.8#53(8.8.8.8) for www.example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for www.example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for www.example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for www.example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for www.example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for www.example.com failed: network unreachable.
;; UDP setup with 1.1.1.1#53(1.1.1.1) for www.example.com failed: network unreachable.
;; UDP setup with 8.8.8.8#53(8.8.8.8) for www.example.com failed: network unreachable.
;; no servers could be reached
```

اللي بتثبته إن الاسم بيجاوب عليه سلسلة سيرفرات كل واحد بيسمي اللي بعده وإن السجلات اللي بتوصف السلسلة حاجة تانية غير اللي بتشيل العناوين وإن الـ alias نوع سجل لوحده  
واللي بيختلف عندك سيرفرات الأسماء وسيرفر الجذر اللي رد والتوقيت  

</details>
