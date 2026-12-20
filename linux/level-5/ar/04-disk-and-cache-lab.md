# معمل الفصل 4: الكتابة اللي خلصت قبل ما تحصل

الفصل: [04-disk-and-cache.md](04-disk-and-cache.md)  

ده معمل الفصل الرابع لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تكتب نفس البلوك مرتين مرة من الكاش ومرة على القرص على طول  
وتقارن السرعتين  
وبعدها تقرا عدادات النواة اللي بتقول لسه مستني إيه يتكتب  

## اللي محتاجه

لينكس ومعاه `dd` و `sync` و `grep` ونظام ملفات بيقبل الكتابة المباشرة  
وما فيش حاجة محتاجة root  

## الخطوات

1 اكتب من الكاش

```
time dd if=/dev/zero of=/tmp/lab/cache.bin bs=1M count=64
```

2 اكتب على القرص على طول

```
time dd if=/dev/zero of=/tmp/lab/direct.bin bs=1M count=64 oflag=direct
```

3 اقرا النواة لسه ماسكة إيه

```
grep -E '^(nr_dirty|nr_writeback|pgpgout)' /proc/vmstat
```

4 نضّف

```
rm -f /tmp/lab/cache.bin /tmp/lab/direct.bin
```

## علامة النجاح

الخطوة الأولى بتخلص أسرع من التانية كذا مرة والاتنين بيقولوا نفس عدد البايتات  
والتالتة بتطبع عدد الـ dirty وعدد الـ writeback ومجموع الصفحات اللي اتكتبت من الإقلاع  

والكتابة الأولى ما وصلتش القرص لما الأمر رجع وصلت الكاش وعشان كده السرعة مش سرعة قرص  
ولو `oflag=direct` فشل بـ `Invalid argument` يبقى نظام ملفاتك مش بيقبل الكتابة المباشرة هناك والمقارنة محتاجة نظام ملفات تاني  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

<!-- labcheck: not-reproducible -->

<!-- labcheck: needs /tmp/lab -->

الناتج ده بيعتمد على حالة الفصل اللي قبله عملها و الخطوات فوق بتفترض إنها موجودة

```
time dd if=/dev/zero of=/tmp/lab/cache.bin bs=1M count=64
time dd if=/dev/zero of=/tmp/lab/direct.bin bs=1M count=64 oflag=direct
grep -E '^(nr_dirty|nr_writeback|pgpgout)' /proc/vmstat
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

الناتج ده بيعتمد على حالة الفصل اللي قبله عملها و الخطوات فوق بتفترض إنها موجودة

```
64+0 records in
64+0 records out
67108864 bytes (67 MB, 64 MiB) copied, 0.0334482 s, 2.0 GB/s

real	0m0.036s
user	0m0.000s
sys	0m0.017s
64+0 records in
64+0 records out
67108864 bytes (67 MB, 64 MiB) copied, 0.0454294 s, 1.5 GB/s

real	0m0.047s
user	0m0.000s
sys	0m0.009s
nr_dirty 32909
nr_writeback 0
nr_dirty_threshold 75515
nr_dirty_background_threshold 37711
pgpgout 736760
```

اللي بتثبته إن الكتابة السريعة كلام عن الكاش وإن نفس البايتات بتاخد مرتين ونص لما لازم تنزل على القرص وإن العدادات بتقول لسه ما نزلش قد إيه  
واللي بيختلف عندك السرعتين وقيم العدادات  

</details>
