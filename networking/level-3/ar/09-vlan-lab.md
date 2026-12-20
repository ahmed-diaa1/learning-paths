# معمل الفصل 9: اعمل شبكتين على رابط واحد وأثبت الفرق

الفصل: [09-vlan.md](09-vlan.md)  

ده معمل الفصل التاسع وحده  
مش محتاج الفصول اللي بعده  
والوقت المتوقع ربع ساعة  

## اللي هتعمله

هتعمل رابط بين طرفين  
وتحط عليه اتنين VLAN برقمين مختلفين  
وتديهم شبكتين مختلفتين  
وتثبت إن كل واحدة شغالة وإنهم الاتنين على نفس الرابط  

## اللي محتاجه

لينكس فيه iproute2  
وصلاحية على الشبكة  
ولو انت مش root عندك استخدم namespace زي ما في الفصل  

## الخطوات

1 اعمل الطرفين  

```
unshare -Urn sh
ip link add veth0 type veth peer name veth1
ip link set veth0 up; ip link set veth1 up
```

2 اعمل VLAN برقم 10  

```
ip link add link veth0 name veth0.10 type vlan id 10
ip link set veth0.10 up
ip addr add 10.10.10.1/24 dev veth0.10
```

3 اعمل VLAN برقم 20  

```
ip link add link veth0 name veth0.20 type vlan id 20
ip link set veth0.20 up
ip addr add 10.20.20.1/24 dev veth0.20
```

4 اقرا الحالة السريعة  

```
ip -br addr show | grep veth0.
```

5 اقرا الوسم  

```
ip -d link show veth0.10 | tail -1
```

6 جرّب رقم مش مسموح  

```
ip link add link veth0 name bad type vlan id 4095
```

## إزاي تعرف إنك نجحت

الواجهتين ظاهرين في الحالة السريعة بحالة UP  
وكل واحدة عليها عنوان من شبكة مختلفة  
وسطر الوسم بيقول 802.1Q والرقم اللي انت حطيته  
وأمر الرقم 4095 بيرجع خطأ مش واجهة جديدة  

ولو ظهرت واجهة واحدة بس  
يبقى الأمر التاني فشل وانت ما خدتش بالك  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

<!-- labcheck: not-reproducible -->

```
ip -br addr show | grep veth0.
ip -d link show veth0.10 | tail -1
ip link add link veth0 name bad type vlan id 4095
```

المخرجات المتوقعة بالشكل ده  

```
veth1@veth0      UP             fe80::b8c3:fdff:fe61:4c45/64 
veth0@veth1      UP             fe80::347f:7eff:fe70:7ecb/64 
veth0.10@veth0   UP             10.10.10.1/24 fe80::347f:7eff:fe70:7ecb/64 
veth0.20@veth0   UP             10.20.20.1/24 fe80::347f:7eff:fe70:7ecb/64 
    vlan protocol 802.1Q id 10 <REORDER_HDR> addrgenmode eui64 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 
Error: 8021q: Invalid VLAN id.
```

اللي بيختلف عندك هو أرقام الواجهات وعناوين MAC  
واللي ما ينفعش يختلف هو وجود وسم 802.1Q والرقم والخطأ على 4095  

ولو انت عملت الخطوات دي على سويتش حقيقي  
هتحتاج كمان تعمل trunk على المنفذ وتحدد الـ native VLAN  
والفصل اللي بعده هو اللي بيفتح الحتة دي  

</details>
