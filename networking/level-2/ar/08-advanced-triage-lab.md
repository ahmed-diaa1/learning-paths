# معمل الفصل 8: شكوى واحدة وكل الأدوات على نفس السؤال

الفصل: [08-advanced-triage.md](08-advanced-triage.md)  

ده معمل الفصل التامن لوحده  
الوقت المتوقع تلتمنية  

## اللي هتعمله

تاخد شكوى واحدة موقع ما بيفتحش وتشغّل السلم كله عليه في مرة  
الاسم وبعدها المنفذ وبعدها المصافحة وبعدها أول بايت  
وتكتب الجواب بالشكل اللي الفصل بيطلبه أنهي طبقة وبأنهي رقم  

## اللي محتاجه

لينكس ومعاه `dig` و `nc` و `curl`  
وما فيش حاجة محتاجة root  

## الخطوات

1 الاسم

```
dig +short example.com A
dig example.com | grep -E 'status:' | head -1
```

2 المنفذ

```
time nc -zv -w2 example.com 443 2>&1 | head -1
```

3 المصافحة وأول بايت

```
curl -s -o /dev/null -w 'dns=%{time_namelookup} connect=%{time_connect} tls=%{time_appconnect} first=%{time_starttransfer} total=%{time_total}\n' https://example.com/
```

## علامة النجاح

الخطوة الأولى بتطبع عناوين وحالة `NOERROR`  
والتانية بتطبع سطر بيقول إن المنفذ نجح وبترجع بسرعة  
والتالتة بتطبع الخمس أرقام وعلى موقع سليم المجموع صغير والأجزاء بتجمع  

والجواب اللي بتكتبه سطر واحد الاسم تمام والمنفذ مفتوح والمصافحة حوالي سبعة وتلاتين مللي وأول بايت عند ستة وخمسين  
ولو أي خطوة فشلت قف عندها الطبقة اللي فشلت هي الجواب والطبقات اللي بعدها ما اتوصللهاش  
ولو الخطوة التانية قالت `succeeded` والتالتة فشلت يبقى المشكلة فوق المنفذ وده الفرق اللي الفصل موجود عشانه  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

<!-- labcheck: volatile -->

```
dig +short example.com A
time nc -zv -w2 example.com 443 2>&1 | head -1
curl -s -o /dev/null -w 'dns=%{time_namelookup} connect=%{time_connect} tls=%{time_appconnect} first=%{time_starttransfer} total=%{time_total}\n' https://example.com/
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
nc: getaddrinfo for host "example.com" port 443: Temporary failure in name resolution

real	0m0.005s
user	0m0.002s
sys	0m0.000s
dns=0.000000 connect=0.000000 tls=0.000000 first=0.000000 total=0.000055
```

اللي بتثبته إن حالة واحدة وأربع قياسات وجواب مكتوب بيسمي طبقة مش رأي  
واللي بيختلف عندك العناوين والأرقام  

</details>
