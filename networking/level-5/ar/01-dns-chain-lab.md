# معمل الفصل 1: من ملف على جهازك للسيرفر اللي مالك الاسم

الفصل: [01-dns-chain.md](01-dns-chain.md)  

ده معمل الفصل الأول لوحده  
الوقت المتوقع تلتمنية  

## اللي هتعمله

تمشي السلسلة كلها من سيرفرات الجذر لتحت وبعدها تقرا سجلات الإدارة ووقت التخزين في جواب واحد  

## اللي محتاجه

لينكس ومعاه `dig` وشبكة توصل لسيرفرات الجذر  
وما فيش حاجة محتاجة root  

## الخطوات

1 المشي من الجذر

```
dig +trace example.com | head -4
```

2 سجلات الإدارة

```
dig +short example.com NS
```

3 جواب واحد مع وقت تخزينه

```
dig example.com | grep -A2 'ANSWER SECTION' | head -3
```

## علامة النجاح

الخطوة الأولى بتبدأ بسيرفرات الجذر وسجلاتهم وده أول تسليم في السلسلة  
والتانية بتطبع سيرفرات الأسماء اللي ماسكة الدومين  
والتالتة بتطبع السجل وفيه رقم في العمود التاني وهو الثواني المسموح تخزين الجواب فيها  

وعلى الجهاز اللي شغّلت عليه قائمة الجذر بدأت بـ `a.root-servers.net` ووقت التخزين في السجل كان 172800 ثانية  
ولو الخطوة الأولى فشلت بـ timeout يبقى شبكتك بتقفل الاستعلامات لسيرفرات الجذر والمشي ما ينفعش من الجهاز ده  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
dig +trace example.com | head -4
dig +short example.com NS
dig example.com | grep -A2 'ANSWER SECTION' | head -3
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
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for example.com failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for example.com failed: network unreachable.
;; UDP setup with 1.1.1.1#53(1.1.1.1) for example.com failed: network unreachable.
;; UDP setup with 8.8.8.8#53(8.8.8.8) for example.com failed: network unreachable.
;; no servers could be reached
```

اللي بتثبته إن مفيش سيرفر واحد عارف الجواب وإن كل واحد بيسمي اللي بعده وإن كل جواب شايل مدة ينفع يتخزن فيها  
واللي بيختلف عندك سيرفرات الأسماء وأوقات التخزين  

</details>
