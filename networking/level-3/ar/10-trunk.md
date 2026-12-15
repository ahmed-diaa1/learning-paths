# 10 الـ trunk: أكتر من VLAN على نفس الرابط

معمل الفصل: [10-trunk-lab.md](10-trunk-lab.md)  

## الموقف من شغل حقيقي

سويتشين بينهم كابل واحد  
وكل واحد فيه قسمين  
والطلب إن القسمين يعدّوا الكابل ده  
من غير ما يشوفوا بعض  

## الأمر ومخرجاته الحقيقية

الأوامر دي اشتغلت فعلًا على الجهاز اللي بكتب عليه  
جوه namespace فيه صلاحية على الشبكة  

```
unshare -Urn sh -c '
ip link add veth0 type veth peer name veth1
ip link set veth0 up; ip link set veth1 up
for i in 10 20; do
  ip link add link veth0 name veth0.$i type vlan id $i
  ip link add link veth1 name veth1.$i type vlan id $i
  ip link set veth0.$i up; ip link set veth1.$i up
done
ip addr add 10.10.10.1/24 dev veth0.10; ip addr add 10.10.10.2/24 dev veth1.10
ip addr add 10.20.20.1/24 dev veth0.20; ip addr add 10.20.20.2/24 dev veth1.20
ip -br addr show | grep -E "veth[01]\."
ip -d link show veth1.10 | tail -1'
```

المخرجات الحقيقية  

```
veth0.10@veth0   UP             10.10.10.1/24 fe80::8c2:8aff:feb7:88d2/64 
veth1.10@veth1   UP             10.10.10.2/24 fe80::c68:3cff:fedc:a249/64 
veth0.20@veth0   UP             10.20.20.1/24 fe80::8c2:8aff:feb7:88d2/64 
veth1.20@veth1   UP             10.20.20.2/24 fe80::c68:3cff:fedc:a249/64 
    vlan protocol 802.1Q id 10 <REORDER_HDR> addrgenmode eui64 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 
```

## اللي المخرجات بتثبته واللي ما بتثبتوش

اللي بتثبته  
الطرفين شايلين وسم 10 على نفس الرابط  
وكل VLAN ليه شبكته وعنوانه على الطرفين  
والرابط الفيزيائي واحد  

واللي ما بتثبتوش  
ما بتثبتش إن الفريم بيطلع منظم على الكابل  
وما بتثبتش إن السويتش اللي في النص شايل نفس الأرقام  
وما بتثبتش إن القسمين ما بيشوفوش بعض  

واللي بيثبت العزل حاجة واحدة  
إن مفيش واجهة على أي من الطرفين شايلة الاتنين في نفس الشبكة  
وده اللي بنشوفه في الخطوة اللي بعدها  

## الحالة اللي الأمر نفسه بيكدب فيها

بعد ما نحط رقم غلط على طرف واحد  

```
ip link add link veth1 name veth1.30 type vlan id 30
ip link set veth1.30 up
ip addr add 10.10.10.3/24 dev veth1.30
ip route show | grep 10.10
```

المخرجات الحقيقية  

```
10.10.10.0/24 dev veth0.10 proto kernel scope link src 10.10.10.1 
10.10.10.0/24 dev veth1.10 proto kernel scope link src 10.10.10.2 
10.10.10.0/24 dev veth1.30 proto kernel scope link src 10.10.10.3 
```

تلات مسارات لنفس الشبكة على تلات واجهات  
والجدول شكله سليم  
والواجهة الغلط شغالة وبعنوان  
والحقيقة إن العنوان ده على VLAN تاني  
واللي بيقرا الجدول بس بيشوف تلات مسارات صح ومش شايف إن واحد منهم على وسم غلط  

## إيه اللي بيكسرها

الأول  
الـ native VLAN مختلف بين الطرفين  
الفريم بيطلع من غير وسم وبيوصل في VLAN تاني  

والتاني  
الـ MTU  
الوسم بياخد 4 بايت  
ولو الرابط محدود بـ 1500 بالظبط الحزم الكبيرة بتتكسر  

والتالت  
عدد الأرقام  
لو حطيت رقم على طرف ونسيته على الطرف التاني  
الواجهة بتفضل UP والحركة ما بتعديش  
والحالة ما بتقولش إن في وسم ناقص في النص  

## التمرين

اعمل رابط واحد بين طرفين  
وحط عليه VLAN 10 و VLAN 20 على الطرفين  
وورّي بوسم على الطرفين  
وبعدين حط رقم مختلف على طرف واحد  
واكتب في تلات سطور إيه اللي الحالة بتقوله وإيه اللي مش بتقوله  

<details>
<summary>الإجابة</summary>

```
unshare -Urn sh -c '
ip link add veth0 type veth peer name veth1
ip link set veth0 up; ip link set veth1 up
for i in 10 20; do ip link add link veth0 name veth0.$i type vlan id $i; ip link add link veth1 name veth1.$i type vlan id $i; ip link set veth0.$i up; ip link set veth1.$i up; done
ip -d link show veth0.10 | tail -1
ip -d link show veth1.10 | tail -1
ip -d link show veth1.30 | tail -1'
```

المخرجات الحقيقية  

```
    vlan protocol 802.1Q id 10 <REORDER_HDR> addrgenmode eui64 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 
    vlan protocol 802.1Q id 10 <REORDER_HDR> addrgenmode eui64 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 
    vlan protocol 802.1Q id 30 <REORDER_HDR> addrgenmode eui64 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 
```

التلات سطور  
الحالة بتقول إن كل واجهة شغالة وعليها عنوان  
والحالة ما بتقولش إن الوسمين على الطرفين بيتفقوا  
والوسم هو الشيء الوحيد اللي بيقول إن الاتنين في نفس القسم  

</details>
