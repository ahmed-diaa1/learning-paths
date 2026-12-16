# معمل الفصل 3: نفس الجهاز متشاف من جوه namespace

الفصل: [03-namespaces.md](03-namespaces.md)  

ده معمل الفصل التالت لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تقرا أرقام الـ namespaces اللي الـ shell بتاعك عايش فيها  
وبعدها تبدأ shell في namespaces جديدة وتقراها تاني  
وتبص على واجهات الشبكة اللي بيشوفها وده أوضح فرق بينها وبين virtual machine  

## اللي محتاجه

لينكس ومعاه `unshare` و `ls` و `ip` و user namespaces مفعّلة  
وما فيش حاجة محتاجة root وده بالظبط معنى `-Ur`  

## الخطوات

1 اقرا الـ namespaces بتاعتك

```
ls -l /proc/self/ns
```

2 ابدأ shell في user و network namespace جديدة واقراها هناك

```
unshare -Urn sh -c 'ls -l /proc/self/ns; ip -br link'
```

3 اخرج واقرا بتاعتك تاني

```
ls -l /proc/self/ns | head -3
```

## علامة النجاح

الخطوة الأولى بتطبع سطر لكل نوع namespace وكل واحد لينك لرقم بين قوسين  
والتانية بتطبع نفس القائمة بأرقام مختلفة لـ `net` و `user` وقائمة واجهات فيها الـ loopback والأنفاق بس  
والتالتة بتطبع أرقامك الأصلية تاني لأن اللي عملته جوه ما غيرش بره  

الأرقام هي هوية الـ namespace واتنين عمليات في نفس الـ namespace بيوروك نفس الرقم للنوع ده  
ولو الخطوة التانية فشلت بـ `Operation not permitted` يبقى user namespaces مقفولة على جهازك وساعتها نفس العرض محتاج حاوية أو root  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
ls -l /proc/self/ns | head -6
unshare -Urn sh -c 'ls -l /proc/self/ns | head -4; ip -br link'
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
total 0
lrwxrwxrwx 1 sandbox sandbox 0 Dec 16 10:51 cgroup -> cgroup:[4026531835]
lrwxrwxrwx 1 sandbox sandbox 0 Dec 16 10:51 ipc -> ipc:[4026531839]
lrwxrwxrwx 1 sandbox sandbox 0 Dec 16 10:51 mnt -> mnt:[4026531832]
lrwxrwxrwx 1 sandbox sandbox 0 Dec 16 10:51 net -> net:[4026531833]
lrwxrwxrwx 1 sandbox sandbox 0 Dec 16 10:51 pid -> pid:[4026531836]
total 0
lrwxrwxrwx 1 root root 0 Dec 16 10:51 cgroup -> cgroup:[4026531835]
lrwxrwxrwx 1 root root 0 Dec 16 10:51 ipc -> ipc:[4026531839]
lrwxrwxrwx 1 root root 0 Dec 16 10:51 mnt -> mnt:[4026531832]
lo               DOWN           00:00:00:00:00:00 <LOOPBACK> 
tunl0@NONE       DOWN           0.0.0.0 <NOARP> 
gre0@NONE       DOWN           0.0.0.0 <NOARP> 
gretap0@NONE    DOWN           00:00:00:00:00:00 <BROADCAST,MULTICAST> 
```

اللي بتثبته إن الحاوية namespaces على نواة واحدة وإن الأرقام هي الهوية وإن الجوه يختلف تماماً والنواة هي هي  
واللي بيختلف عندك الأرقام وهل user namespaces مسموحة أصلاً  

</details>
