# معمل الفصل 2: احسب الشبكة بإيدك وبعدها اتأكد

الفصل: [02-ip-and-subnets.md](02-ip-and-subnets.md)  

ده معمل الفصل التاني لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تاخد عنوان واحد ببادئة وتحسب الشبكة وعنوان البرودكاست وكام جهاز يدخل  
وتتأكد من حسابك على الجهاز  
وبعدها تبص على عنوان بنفس الشكل وعلى شبكة تانية  

## اللي محتاجه

لينكس ومعاه `python3` و `ip`  
وما فيش حاجة محتاجة root  

## الخطوات

1 احسب شبكة واحدة

```
python3 -c "
import ipaddress
n = ipaddress.ip_network('192.168.10.37/26', strict=False)
print('network', n.network_address, 'broadcast', n.broadcast_address, 'hosts', n.num_addresses - 2)
print('mask', n.netmask, 'prefix', n.prefixlen)
"
```

2 اسأل الجهاز هو على أنهي شبكة وبأنهي قناع

```
ip -br addr show scope global
ip route | grep 'scope link'
```

3 اسأل عنوان بعيد هيروح فين

```
ip route get 1.1.1.1
```

## علامة النجاح

الخطوة الأولى بتطبع `192.168.10.0` كشبكة و`192.168.10.63` كبرودكاست و`62` جهاز يدخل  
والتانية بتوري عنوانك بباديئته ومسار `scope link` اللي بيسمي نفس الشبكة  
والتالتة بتطبع الجيت واي والعنوان المصدر  

وعدد الأجهزة المتاحة أقل من البلوك باتنين لأن أول عنوان هو الشبكة وآخر واحد هو البرودكاست  
ولو جواب الخطوة الأولى مختلف عندك عد البتات فالبادئة `/26` بتسيب 6 بت للأجهزة و2 أس 6 يساوي 64 عنوان  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
python3 -c "
import ipaddress
n = ipaddress.ip_network('192.168.10.37/26', strict=False)
print('network', n.network_address, 'broadcast', n.broadcast_address, 'hosts', n.num_addresses - 2)
print('mask', n.netmask, 'prefix', n.prefixlen)
"
ip route get 1.1.1.1
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
network 192.168.10.0 broadcast 192.168.10.63 hosts 62
mask 255.255.255.192 prefix 26
1.1.1.1 via 172.20.0.1 dev eth0 src 172.20.7.214 uid 1000 
    cache 
```

اللي بتثبته إن القناع هو اللي بيحول العنوان لشبكة وإن الحساب ينفع تتأكد منه وإن الجهاز بيجاوب نفس السؤال بطريقته من جدول التوجيه  
واللي بيختلف عندك عناوينك انت  

</details>
