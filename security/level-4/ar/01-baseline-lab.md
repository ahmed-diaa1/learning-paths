# معمل الفصل 1: خط أساس لمجلد بيتقارن بعدين

الفصل: [01-baseline.md](01-baseline.md)  

ده معمل الفصل الأول لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تاخد بصمات كل ملف في مجلد وتحفظها بره المجلد  
وتغير ملف واحد  
وبعدها تقارن المجلد كله بأمر واحد وتشوفه بيسمي الملف اللي اتحرك  

## اللي محتاجه

لينكس ومعاه `find` و `sha256sum` و `sort`  
وما فيش حاجة محتاجة root  

## الخطوات

1 ابني خط الأساس

```
mkdir -p /tmp/lab/base/data && cd /tmp/lab/base
echo alpha > data/a.txt && echo beta > data/b.txt && echo gamma > data/c.txt
find data -type f -exec sha256sum {} + | sort -k2 > baseline.txt
cat baseline.txt
```

2 غير ملف واحد

```
echo 'alpha changed' > data/a.txt
```

3 قارن المجلد بخط الأساس

```
sha256sum -c baseline.txt; echo "exit=$?"
```

## علامة النجاح

الخطوة الأولى بتطبع تلات سطور كل واحد بصمة ومسار  
والتالتة بتطبع `data/a.txt: FAILED` و`data/b.txt: OK` و`data/c.txt: OK` وتحذير بواحد مش مطابق وبتطلع بكود `1`  

وخط الأساس بيتحفظ بره المجلد اللي بيوصفه وده الجزء اللي الناس بتغلطه خط أساس محفوظ جوه الشجرة اللي بيقيسها بيتغير بنفس الحدث اللي موجود عشان يكشفه  
ولو ضفت ملف جديد للمجلد الفحص ما هيلاحظوش لأن خط الأساس يعرف الملفات اللي اتبنى منها بس والفجوة دي تستاهل تتكتب جنب الفحص  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
find data -type f -exec sha256sum {} + | sort -k2 > baseline.txt
echo 'alpha changed' > data/a.txt
sha256sum -c baseline.txt; echo "exit=$?"
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
2c8b08da5ce60398e1f19af0e5dccc744df274b826abe585eaba68c525434806  data/a.txt
...
data/a.txt: FAILED
data/b.txt: OK
data/c.txt: OK
sha256sum: WARNING: 1 computed checksum did NOT match
exit=1
```

اللي بتثبته إن خط الأساس قائمة ومكان يتحفظ فيه وإن المقارنة بتسمي الملف وإن كود الخروج هو اللي سكربت بيقراه  
واللي بيختلف عندك البصمات وما فيش حاجة في الشكل  

</details>
