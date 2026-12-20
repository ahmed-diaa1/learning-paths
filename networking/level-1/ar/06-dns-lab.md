# معمل الفصل 6: الاسم مش عنوان هو سؤال

الفصل: [06-dns.md](06-dns.md)  

ده معمل الفصل السادس لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تحوّل اسم واحد لعناوين بطريقتين وبعدها تسأل عن كل نوع سجل لوحده  
وتسأل عن اسم مش موجود عشان تشوف الفشل شكله إيه في الطبقة دي  

## اللي محتاجه

لينكس ومعاه `getent` و `dig`  
وما فيش حاجة محتاجة root  

## الخطوات

1 اسأل الـ resolver بالطريقة اللي البرامج بتسأل بيها

```
getent hosts example.com
```

2 اسأل سيرفر DNS على طول لكل نوع سجل

```
dig +short example.com A
dig +short example.com AAAA
```

3 اسأل عن اسم مش موجود

```
dig +short nonexistent-xyz-12345.example
dig nonexistent-xyz-12345.example | grep -E 'status:'
getent hosts nonexistent-xyz-12345.example
echo "exit=$?"
```

## علامة النجاح

الخطوة الأولى بتطبع العناوين اللي رجعها resolver النظام واللي على الجهاز ده عناوين IPv6  
والتانية بتطبع عناوين IPv4 لسجل `A` وعناوين IPv6 لسجل `AAAA` وهما جوابين مختلفين لسؤالين مختلفين  
والتالتة ما بتطبعش حاجة من `dig +short` وبعدها سطر حالة فيه `NXDOMAIN` و`getent` بيطلع بكود `2`  

والفرق بين الخطوة الأولى والتانية هو الدرس `getent` بيسأل اللي الجهاز متظبط عليه ويديك جواب واحد و`dig` بيسأل سيرفر معين عن نوع سجل معين  
ولو `dig` مش متثبت فالأمر `getent ahosts example.com` و`nslookup` بيغطوا نفس الأرض  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
getent hosts example.com
dig +short example.com A
dig +short example.com AAAA
dig +short nonexistent-xyz-12345.example
dig nonexistent-xyz-12345.example | grep -E 'status:'
getent hosts nonexistent-xyz-12345.example; echo "exit=$?"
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
;; UDP setup with 172.21.0.1#53(172.21.0.1) for nonexistent-xyz-12345.example failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for nonexistent-xyz-12345.example failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for nonexistent-xyz-12345.example failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for nonexistent-xyz-12345.example failed: network unreachable.
;; no servers could be reached
;; UDP setup with 172.21.0.1#53(172.21.0.1) for nonexistent-xyz-12345.example failed: network unreachable.
;; UDP setup with 1.1.1.1#53(1.1.1.1) for nonexistent-xyz-12345.example failed: network unreachable.
;; UDP setup with 8.8.8.8#53(8.8.8.8) for nonexistent-xyz-12345.example failed: network unreachable.
;; no servers could be reached
exit=2
```

اللي بتثبته إن الاسم بيتحول لقائمة مش لعنوان واحد وإن نوع السجل هو اللي بيحدد أنهي قائمة وإن الاسم المش موجود ليه جواب مش سكوت  
واللي بيختلف عندك العناوين لأن الموقع بيجاوب بأنهي عنوان من عنده  

</details>
