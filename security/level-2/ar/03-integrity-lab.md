# معمل الفصل 3: بصمات بتحفظها وملف واحد بتغيره

الفصل: [03-integrity.md](03-integrity.md)  

ده معمل الفصل التالت لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تاخد بصمات ملفين وتحفظهم في قائمة  
وتغير ملف واحد  
وبعدها تسيب الجهاز يقارن القائمة بالملفات ويسمي اللي اتغير  

## اللي محتاجه

لينكس ومعاه `sha256sum`  
وما فيش حاجة محتاجة root  

## الخطوات

1 خد البصمات

```
mkdir -p /tmp/lab/integrity && cd /tmp/lab/integrity
echo one > a.txt && echo two > b.txt
sha256sum a.txt b.txt > manifest.txt
cat manifest.txt
```

2 غير ملف واحد وسيب التاني

```
echo tampered > a.txt
```

3 قارن القائمة بالملفات

```
sha256sum -c manifest.txt
echo "exit=$?"
```

## علامة النجاح

الخطوة الأولى بتطبع سطرين كل واحد بصمة واسم ملف  
والتالتة بتطبع `a.txt: FAILED` و`b.txt: OK` وبعدها تحذير إن checksum واحد ما طابقش وبتطلع بكود `1`  

والقائمة هي اللي بتخلي ده مفيد البصمات اتاخدت قبل التغيير والمقارنة أمر واحد بيسمي الملف  
ولو غيرت `b.txt` بدله بيتبدلوا الأسماء والباقي زي ما هو وده اللي بيوريك إن الفحص بيقرا القائمة مش بيخمن  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
cd /tmp/lab/integrity && sha256sum a.txt b.txt > manifest.txt && cat manifest.txt
echo tampered > a.txt
sha256sum -c manifest.txt; echo "exit=$?"
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
2c8b08da5ce60398e1f19af0e5dccc744df274b826abe585eaba68c525434806  a.txt
27dd8ed44a83ff94d557f9fd0412ed5a8cbca69ea04922d88c01184a07300a5a  b.txt
a.txt: FAILED
b.txt: OK
sha256sum: WARNING: 1 computed checksum did NOT match
exit=1
```

اللي بتثبته إن بصمة اتاخدت قبل التغيير ادعاء تقدر تختبره بعدين وإن الفحص بيسمي الملف وإن كود الخروج بيشيل الجواب لسكربت  
واللي بيختلف عندك البصمات وما فيش حاجة تانية  

</details>
