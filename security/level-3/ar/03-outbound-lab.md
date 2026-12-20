# معمل الفصل 3: اتصال خارجي واحد متتبوع لحد برنامجه

الفصل: [03-outbound.md](03-outbound.md)  

ده معمل الفصل التالت لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تفتح اتصال من عندك وتخليه مفتوح وبعدها تلاقيه في جدول السوكيتس وتتبعه لحد البرنامج والملف التنفيذي وسطر الأوامر  

## اللي محتاجه

لينكس ومعاه `python3` و `ss` و `tr` و `ls`  
وما فيش حاجة محتاجة root وانت بتقرا عمليتك انت بس  

## الخطوات

1 افتح اتصال وخليه مفتوح

```
python3 -c "
import socket, time
s = socket.create_connection(('example.com', 443))
print('connected', flush=True)
time.sleep(15)
" &
P=$!
sleep 2
```

2 لاقيه في الجدول

```
ss -tnp | grep "pid=$P"
```

3 اتبعه لحد البرنامج

```
ls -l /proc/$P/exe
tr '\0' ' ' < /proc/$P/cmdline | cut -c1-60; echo
kill $P
```

## علامة النجاح

الخطوة الأولى بتطبع `connected` وبتسيب العملية في الخلفية  
والتانية بتطبع سطر `ESTAB` واحد فيه عنوانك المحلي ومنفذك وعنوان الطرف التاني ومنفذه واسم العملية ورقمها  
والتالتة بتطبع الملف التنفيذي اللي العملية جاءت منه وبداية سطر أوامرها  

والقرايات التلاتة دي بتجاوب سؤال الاتصال الخارجي أنهي برنامج وأنهي ملف تنفيذي وإيه اللي اتقاله يعمله  
والاتصال اللي مفيش جنبه عملية في الخطوة التانية اتصال مش مسموح لك تشوفه وده بيحصل في عمليات مستخدمين تانيين ودي نتيجة مش ثغرة في طريقتك  
ولو الخطوة التانية ما وريتش سطر خالص يبقى الاتصال اتقفل قبل ما تبص والنوم أطول هو الحل  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

<!-- labcheck: volatile -->

```
python3 -c "
import socket, time
s = socket.create_connection(('example.com', 443))
print('connected', flush=True)
time.sleep(15)
" &
P=$!; sleep 2
ss -tnp | grep "pid=$P"
ls -l /proc/$P/exe
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

الناتج ده بيعتمد على حالة الفصل اللي قبله عملها و الخطوات فوق بتفترض إنها موجودة

```
Traceback (most recent call last):
  File "<string>", line 3, in <module>
  File "/usr/lib/python3.10/socket.py", line 824, in create_connection
    for res in getaddrinfo(host, port, 0, SOCK_STREAM):
  File "/usr/lib/python3.10/socket.py", line 955, in getaddrinfo
    for res in _socket.getaddrinfo(host, port, family, type, proto, flags):
socket.gaierror: [Errno -3] Temporary failure in name resolution
ls: cannot access '/proc/11/exe': No such file or directory
```

اللي بتثبته إن سطر السوكيت شايل العنوان والمنفذ والحالة والمالك وإن المالك عملية تقدر تقراها من مجلدها  
واللي بيختلف عندك المنافذ ورقم العملية والعنوان اللي الاسم اتحل له  

</details>
