# معمل الفصل 3: اقرا عملية واحدة من proc

الفصل: [03-proc.md](03-proc.md)  

ده معمل الفصل التالت لوحده  
الوقت المتوقع عشر دقايق  

## اللي هتعمله

تشغّل عملية وبعدها تقرا حالتها وذاكرتها وخيوطها ومجموعتها وملفاتها المفتوحة والـ cgroup بتاعها وحدودها من مجلدها في `proc` على طول  

## اللي محتاجه

لينكس ومعاه `ps` و `grep` و `ls` و `cat` و `sleep` و `kill`  
وما فيش حاجة محتاجة root وانت بتقرا عمليتك انت بس  

## الخطوات

1 شغّل عملية نايمة واقرا حالتها

```
sleep 60 &
SP=$!
grep -E '^(Name|State|VmRSS|Threads|Groups)' /proc/$SP/status
```

2 اقرا ملفاتها المفتوحة والـ cgroup بتاعها

```
ls -l /proc/$SP/fd
cat /proc/$SP/cgroup
```

3 اقرا حدودها وبعدها وقّفها

```
grep 'Max open files' /proc/$SP/limits
kill $SP
```

## علامة النجاح

الخطوة الأولى بتطبع خمس سطور الاسم `sleep` وحرف الحالة وذاكرتها المقيمة بالـ kB وعدد خيوط 1 ورقم مجموعتك  
والتانية بتطبع تلات واصفات ملفات بأرقام 0 و 1 و 2 وسطر cgroup واحد  
والتالتة بتطبع سطر حدود واحد فيه رقمين الحد اللين والحد الصلب  

ولو الخطوة التانية طلعت خطأ صلاحية على `fd` يبقى انت بتقرا عملية مستخدم تاني فاقرا عمليتك انت  
ولو الخطوة الأولى طلعت `State: Z` يبقى العملية زومبي مستنية أبوها يجمعها وده موضوع الفصل العاشر  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

<!-- labcheck: not-reproducible -->

```
sleep 60 &
SP=$!
grep -E '^(Name|State|VmRSS|Threads|Groups)' /proc/$SP/status
ls -l /proc/$SP/fd
grep 'Max open files' /proc/$SP/limits
kill $SP
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
Name:	sleep
State:	S (sleeping)
Groups:	1000 
VmRSS:	    2016 kB
Threads:	1
total 0
lr-x------ 1 sandbox sandbox 64 Dec 20 22:08 0 -> /dev/null
l-wx------ 1 sandbox sandbox 64 Dec 20 22:08 1 -> pipe:[223732]
l-wx------ 1 sandbox sandbox 64 Dec 20 22:08 2 -> pipe:[223732]
Max open files            1024                 4096                 files     
```

اللي بتثبته إن العملية مجلد حقائق وكل أداة بتوريك عملية هي بتقرا المجلد ده  
واللي بيختلف عندك الأرقام والمجموعة وأرقام الأنابيب  

</details>
