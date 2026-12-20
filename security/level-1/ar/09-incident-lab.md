# معمل الفصل 9: أربع خطوات بالترتيب على حادثة صغيرة انت بتعملها

الفصل: [09-incident.md](09-incident.md)  

ده معمل الفصل التاسع لوحده  
الوقت المتوقع تلتمنية  

## اللي هتعمله

تعمل تغيير صغير على جهازك شكله زي حاجة حصلت وبعدها تمشي أول أربع خطوات في الحادثة بالترتيب إيه اللي اتغير ومين هنا وإيه اللي سامع وإيه اللي حفظته  
والهدف الترتيب مش التغيير  

## اللي محتاجه

لينكس ومعاه `touch` و `find` و `who` و `ss` و `sha256sum` و `cp`  
وما فيش حاجة محتاجة root  

## الخطوات

1 اعمل التغيير

```
mkdir -p /tmp/lab/incident && cd /tmp/lab/incident
touch note.txt && echo 'someone was here' > note.txt
```

2 الخطوة الأولى إيه اللي اتغير في آخر عشر دقايق

```
find /tmp/lab -newermt '-10 minutes' -type f 2>/dev/null | head -5
```

3 الخطوة التانية والتالتة مين هنا وإيه اللي سامع

```
who
ss -ltn | grep -c LISTEN
```

4 الخطوة الرابعة احفظ قبل ما تلمس أي حاجة

```
cp /tmp/lab/incident/note.txt /tmp/lab/incident/note.txt.copy
sha256sum /tmp/lab/incident/note.txt /tmp/lab/incident/note.txt.copy
```

## علامة النجاح

الخطوة التانية بتعرض الملفات اللي اتغيرت وملفك الجديد في القائمة  
والتالتة بتطبع محدش داخل وعدد السامعين  
والرابعة بتطبع بصمتين متطابقتين واحدة للملف وواحدة للنسخة  

والترتيب مهم لأن الخطوة الرابعة لازم تحصل قبل ما تنظف أي حاجة ولأن عدد بتاخده قبل ما تعرف إيه اللي اتغير رقم من غير سؤال  
وبصمتين متطابقتين بيثبتوا إن النسخة نفس البايتات وده اللي بيخليها دليل مش نسخة احتياطية  
ولو الخطوة التانية عرضت ملفات ما كنتش متوقعها يبقى دول أول حاجة في ملاحظاتك قبل اللي انت عملته  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
find /tmp/lab -newermt '-10 minutes' -type f 2>/dev/null | head -5
who
ss -ltn | grep -c LISTEN
sha256sum /tmp/lab/incident/note.txt /tmp/lab/incident/note.txt.copy
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
/tmp/lab/incident/note.txt.copy
/tmp/lab/incident/note.txt
0
250f62f7427a5f420ea8c98b764390d0c65ee353e143fd07b43adf5beca2ffca  /tmp/lab/incident/note.txt
250f62f7427a5f420ea8c98b764390d0c65ee353e143fd07b43adf5beca2ffca  /tmp/lab/incident/note.txt.copy
```

اللي بتثبته إن أربع خطوات بالترتيب بتطلع سجل حد تاني يقدر يمشي عليه وإن حفظ ملف مع بصمته هو الفرق بين حكاية ودليل  
واللي بيختلف عندك أنهي ملفات اتغيرت وعدد السامعين  

</details>
