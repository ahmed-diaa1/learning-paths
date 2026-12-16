# معمل الفصل 4: الفحص اللي بيقارن الملفات باللي اتثبت

الفصل: [04-is-the-file-what-was-installed.md](04-is-the-file-what-was-installed.md)  

ده معمل الفصل الرابع لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تطلب من مدير الحزم يفحص حزمة واحدة على البصمات اللي سجلها وتقرا قائمة ملفاتها وبعدها تقرا الملف اللي بيتقارن بيه  

## اللي محتاجه

دبيان أو أوبونتو ومعاه `dpkg` و `ls` و `grep`  
وما فيش حاجة محتاجة root  

## الخطوات

1 شغّل الفحص

```
dpkg -V coreutils; echo "exit=$?"
```

2 اقرا ملفات الحزمة

```
dpkg -L coreutils | head -3
```

3 اقرا ملف البصمات

```
ls -l /var/lib/dpkg/info/coreutils.md5sums
grep -c . /var/lib/dpkg/info/coreutils.md5sums
```

## علامة النجاح

الخطوة الأولى ما بتطبعش حاجة لما كل الملفات مطابقة وبتطبع سطر لكل ملف مش مطابق بيبدأ بكلمة زي `missing`  
والتانية بتطبع مسارات أولهم `/`  
والتالتة بتطبع ملف البصمات وعدد سطوره و220 على الجهاز اللي شغّلت عليه  

وعلى الجهاز ده الفحص بلغ عن تلات ملفات توثيق مش موجودة ولسه طلع بكود `0` وده الزوج اللي الفصل عايزك تشيله مع بعض لقى فرق وكود الخروج ما قالش  
ولو الخطوة الأولى ما طبعتش أي حاجة يبقى حزمتك ما اتلمستش بالنسبة للبصمات دي وده مش معناه آمنة  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
dpkg -V coreutils; echo "exit=$?"
dpkg -L coreutils | head -3
ls -l /var/lib/dpkg/info/coreutils.md5sums; grep -c . /var/lib/dpkg/info/coreutils.md5sums
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
missing     /usr/share/doc/coreutils/AUTHORS
missing     /usr/share/doc/coreutils/NEWS.Debian.gz
missing     /usr/share/doc/coreutils/NEWS.gz
exit=0
/.
/bin
/bin/cat
/var/lib/dpkg/info/coreutils.md5sums
220
```

اللي بتثبته إن الفحص بيقارن ملفات النهارده بقائمة اتكتبت وقت التثبيت وإنه بيسمي فروق مش خطر وإن كود خروجه ما بيشيلش الفرق  
واللي بيختلف عندك الملفات اللي بيبلغ عنها وهل بيبلغ أصلاً  

</details>
