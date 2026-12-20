# معمل الفصل 8: تلات أعطال شكلها واحد من بره

الفصل: [08-troubleshooting.md](08-troubleshooting.md)  

ده معمل الفصل التامن لوحده  
الوقت المتوقع تلتمنية  

## اللي هتعمله

تكسر تلات حاجات مختلفة وتقرا التلات إجابات المختلفة  
اسم مش موجود ومنفذ بيرفض وجهاز ما بيردش أبداً  
وتلاحظ إن التالت هو الوحيد اللي بيكلفك وقت مستني  

## اللي محتاجه

لينكس ومعاه `dig` و `getent` و `curl`  
وما فيش حاجة محتاجة root  

## الخطوات

1 اسم مش موجود

```
dig +short nonexistent-xyz-12345.example
dig nonexistent-xyz-12345.example | grep -E 'status:'
getent hosts nonexistent-xyz-12345.example
echo "exit=$?"
```

2 منفذ مفيش حاجة وراه

```
curl -sS http://127.0.0.1:9999/
echo "exit=$?"
```

3 عنوان ما بيردش أبداً

```
curl -sS -m 3 http://10.255.255.1/
echo "exit=$?"
```

## علامة النجاح

الخطوة الأولى ما بتطبعش حاجة من الأمر الأول وبعدها سطر حالة فيه `NXDOMAIN` وبعدها `getent` بيطلع بكود `2`  
والتانية بتطبع رسالة بتقول إن الاتصال اترفض وكود الخروج `7`  
والتالتة بتطبع رسالة بتقول إن الاتصال عمل timeout وده خد تلات ثواني لأن `-m 3` كان الحد  

ودول تلات طبقات مختلفة الاسم والمنفذ والمسار  
وجواب الرفض رجع فوراً ومعناه إن فيه حاجة ردت وقالت لأ أما الـ timeout فمعناه إن محدش رد خالص ودي الحالة اللي سلم الفصل فيها بينقذك من التخمين  
ولو الخطوة التالتة رجعت بسرعة بخطأ بدل ما تستنى يبقى شبكتك بترفض العنوان وانت خارج وده جواب رابع يستاهل الملاحظة  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
dig +short nonexistent-xyz-12345.example
dig nonexistent-xyz-12345.example | grep -E 'status:'
getent hosts nonexistent-xyz-12345.example; echo "exit=$?"
curl -sS http://127.0.0.1:9999/; echo "exit=$?"
curl -sS -m 3 http://10.255.255.1/; echo "exit=$?"
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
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
curl: (7) Failed to connect to 127.0.0.1 port 9999 after 0 ms: Connection refused
exit=7
curl: (7) Couldn't connect to server
exit=7
```

اللي بتثبته إن نص الخطأ وكود الخروج بيسمّوا الطبقة وإن المرفوض والساكت نتيجتين مختلفتين وإن الساكت هو الوحيد اللي الوقت فيه هو الدليل  
واللي بيختلف عندك الأرقام في الرسايل وهل شبكتك بتسيب الطلب الأخير يخرج أصلاً  

</details>
