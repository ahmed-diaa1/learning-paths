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

```
time dd if=/dev/zero of=/tmp/lab/cache.bin bs=1M count=64
time dd if=/dev/zero of=/tmp/lab/direct.bin bs=1M count=64 oflag=direct
grep -E '^(nr_dirty|nr_writeback|pgpgout)' /proc/vmstat
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
67108864 bytes (67 MB, 64 MiB) copied, 0.0160115 s, 4.2 GB/s

real	0m0.017s
user	0m0.000s
sys	0m0.017s
67108864 bytes (67 MB, 64 MiB) copied, 0.0388249 s, 1.7 GB/s

real	0m0.040s
user	0m0.000s
sys	0m0.006s
nr_dirty 5
nr_writeback 1
pgpgout 153104
```

اللي بتثبته إن الكتابة السريعة كلام عن الكاش وإن نفس البايتات بتاخد مرتين ونص لما لازم تنزل على القرص وإن العدادات بتقول لسه ما نزلش قد إيه  
واللي بيختلف عندك السرعتين وقيم العدادات  

</details>
