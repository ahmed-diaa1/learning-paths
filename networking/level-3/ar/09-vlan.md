# 9 الـ VLAN: تقسم الشبكة على نفس الكابل

معمل الفصل: [09-vlan-lab.md](09-vlan-lab.md)  

## الموقف من شغل حقيقي

قسمين على نفس السويتش  
المحاسبة بتقول إن جهاز من قسم تاني وصل لملفاتها  
والسؤال الأول اللي بيتسأل في الحالة دي  
هما فعلًا على شبكة واحدة ولا على اتنين  

## الأمر ومخرجاته الحقيقية

الأوامر دي اشتغلت فعلًا على الجهاز اللي بكتب عليه  
جوه namespace فيه صلاحية على الشبكة  
عشان كده الأولوية هنا مش على السويتشات بس  

```
unshare -Urn sh -c '
ip link add veth0 type veth peer name veth1
ip link set veth0 up; ip link set veth1 up
ip link add link veth0 name veth0.10 type vlan id 10
ip link add link veth0 name veth0.20 type vlan id 20
ip link set veth0.10 up; ip link set veth0.20 up
ip addr add 10.10.10.1/24 dev veth0.10
ip addr add 10.20.20.1/24 dev veth0.20
ip -d link show veth0.10
ip route get 10.10.10.9'
```

المخرجات الحقيقية  

```
13: veth0.10@veth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether 2e:3a:c4:7b:df:c7 brd ff:ff:ff:ff:ff:ff promiscuity 0 minmtu 0 maxmtu 65535 
    vlan protocol 802.1Q id 10 <REORDER_HDR> addrgenmode eui64 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 
10.10.10.9 dev veth0.10 src 10.10.10.1 uid 0 
    cache 
```

والتلات أخطاء اللي بتظهر لما تغلط  

```
ip link add link veth0 name bad type vlan id 4095
Error: 8021q: Invalid VLAN id.
ip link add link veth0 name dup type vlan id 10
Error: 8021q: VLAN device already exists.
ip link add link veth0 name lo.10 type vlan id 10
RTNETLINK answers: Operation not permitted
```

## اللي المخرجات بتثبته واللي ما بتثبتوش

اللي بتثبته  
الواجهة veth0.10 حاملة وسم 802.1Q برقم 10  
وكل واجهة VLAN ليها عنوانها وشبكتها لوحدها  
والراوتنج بيعرف يطلع من أنهي واجهة  

واللي ما بتثبتوش  
ما بتثبتش إن السويتش اللي على الطرف التاني معدّي نفس الأرقام  
وما بتثبتش إن حد ما يقدرش يوصل بينهم  
لو الجهاز نفسه شايل الاتنين يبقى هو بيوصل بينهم من جوه  

والرقم 4094 هو آخر رقم مسموح  
و4095 محجوز للاستخدام الداخلي  
وعشان كده الأمر بيرفضه  

## إيه اللي بيكسرها

الأول  
عدم تطابق الـ native VLAN بين السويتش والجهاز  
الفريمات بتطلع من غير وسم وبتوصل في VLAN تاني  

والتاني  
الـ MTU  
الوسم بياخد 4 بايت من الفريم  
لو الحد عندك 1500 بالظبط على الرابط اللي شايل الوسم  
حزم كبيرة ممكن تتقسم أو تتكسر  

والتالت  
إنك تحسب الواجهات على إنها عزل  
وواجهتين VLAN على نفس الجهاز بيربطوا بينهم من غير أي سويتش  

## الحالة اللي الأمر نفسه بيكدب فيها

`ip -br addr show` بيعرض veth0.10 و veth0.20 بحالتهم UP  
والشكل ده بيقول إن القسمين منفصلين  
وهما الاتنين راكبين على نفس الواجهة الفيزيائية  
واللي بيقرا الحالة بس من غير ما يبص على `ip -d link show`  
مش شايف الوسم ولا الرقم ولا حتى إنهم على نفس الرابط  

وكمان `ip link show` على السويتش مالوش أي علاقة باللي على الجهاز  
الرقمين بيتفقوا في الاسم ويختلفوا في القيمة  

## التمرين

اعمل واجهتين VLAN على نفس الرابط  
وحط كل واحدة في شبكة مختلفة  
وورّي بأمر واحد إنهم الاتنين شغالين  
وبأمر تاني إنهم على نفس الواجهة  
واكتب في سطرين ليه ده مش عزل حقيقي  

<details>
<summary>الإجابة</summary>

```
unshare -Urn sh -c '
ip link add veth0 type veth peer name veth1
ip link set veth0 up; ip link set veth1 up
ip link add link veth0 name veth0.10 type vlan id 10
ip link add link veth0 name veth0.20 type vlan id 20
ip link set veth0.10 up; ip link set veth0.20 up
ip addr add 10.10.10.1/24 dev veth0.10
ip addr add 10.20.20.1/24 dev veth0.20
ip -br addr show | grep veth0.
ip -d link show veth0.20 | tail -1'
```

المخرجات الحقيقية  

```
veth0.10@veth0   UP             10.10.10.1/24 fe80::2c3a:c4ff:fe7b:dfc7/64 
veth0.20@veth0   UP             10.20.20.1/24 fe80::2c3a:c4ff:fe7b:dfc7/64 
    vlan protocol 802.1Q id 20 <REORDER_HDR> addrgenmode eui64 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65536 
```

الأمر الأول بيوريك إنهم شغالين وعليهم عناوين  
والأمر التاني بيوريك إنهم الاتنين على veth0 وكل واحد بوسمه  

والسطرين  
الفصل بالـ VLAN بيحصل على الرابط مش على الجهاز  
وأي جهاز شايل الاتنين بيبقى هو نقطة الوصل بينهم  
والعزل الحقيقي محتاج السويتش والراوتر كمان  

</details>
