# معمل الفصل 10: وسمين على رابط واحد

الفصل: [10-trunk.md](10-trunk.md)  

ده معمل الفصل العاشر وحده  
الوقت المتوقع عشر دقايق  

## اللي هتعمله

رابط واحد بين طرفين  
عليه VLAN 10 و VLAN 20  
ووسم ظاهر على الطرفين  

## الخطوات

1 جهز الطرفين  

```
unshare -Urn sh
ip link add veth0 type veth peer name veth1
ip link set veth0 up; ip link set veth1 up
```

2 اعمل الوسمين على الطرفين  

```
for i in 10 20; do
  ip link add link veth0 name veth0.$i type vlan id $i
  ip link add link veth1 name veth1.$i type vlan id $i
  ip link set veth0.$i up; ip link set veth1.$i up
done
```

3 اقرا الوسم على الطرفين  

```
ip -d link show veth0.10 | tail -1
ip -d link show veth1.10 | tail -1
```

4 حط رقم مختلف على طرف واحد  

```
ip link add link veth1 name veth1.30 type vlan id 30
ip link set veth1.30 up
ip addr add 10.10.10.3/24 dev veth1.30
```

5 اقرا الجدول  

```
ip route show | grep 10.10
```

## إزاي تعرف إنك نجحت

الوسمين على الطرفين بيقولوا نفس الرقم  
والجدول بعد الخطوة الرابعة فيه تلات مسارات لنفس الشبكة  
وواحد منهم على وسم مختلف  

ولو لقيت مسار واحد بس  
يبقى الخطوة الرابعة ما اشتغلتش عندك  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
ip -d link show veth0.10 | tail -1
ip -d link show veth1.10 | tail -1
ip -d link show veth1.30 | tail -1
```

المخرجات المتوقعة بالشكل ده  

```
    vlan protocol 802.1Q id 10 <REORDER_HDR> addrgenmode eui64 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 
    vlan protocol 802.1Q id 10 <REORDER_HDR> addrgenmode eui64 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 
    vlan protocol 802.1Q id 30 <REORDER_HDR> addrgenmode eui64 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 
```

اللي لازم يتفق هو الرقم في أول سطرين  
واللي لازم يختلف هو التالت  

ولو انت شغال على سويتشين حقيقيين  
الخطوة اللي بعد كده هي `switchport mode trunk` على المنفذ  
وتحديد الـ native VLAN على الطرفين  

</details>
