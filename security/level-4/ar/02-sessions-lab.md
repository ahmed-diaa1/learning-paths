# معمل الفصل 2: مين هنا دلوقتي ومين كان هنا قبل كده

الفصل: [02-sessions.md](02-sessions.md)  

ده معمل الفصل التاني لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تسأل تلات أسئلة منفصلة وتشوف إن ليهم تلات إجابات منفصلة مين عنده terminal دلوقتي وأنهي عمليات بتاعة ناس ومين دخل قبل كده  

## اللي محتاجه

لينكس ومعاه `who` و `ps` و `last`  
وما فيش حاجة محتاجة root  

## الخطوات

1 مين عنده terminal دلوقتي

```
who
```

2 أنهي جلسات موجودة كعمليات

```
ps -eo user,tty,cmd | head -5
```

3 مين دخل قبل كده

```
last -n 3 2>&1 | head -4
```

## علامة النجاح

الخطوة الأولى ما بتطبعش حاجة لما محدش داخل من terminal وده حال الجهاز اللي شغّلت عليه  
والتانية بتطبع عمليات فيها `?` في عمود الـ terminal ومعناه إنهم مش تابعين لأي terminal  
والتالتة بتطبع سجل الجلسات وبيبدأ من إمتى  

والتلات إجابات مختلفة لأنهم بيجاوبوا على تلات أسئلة جلسة terminal وعملية وسجل دخول  
والعملية اللي الـ terminal بتاعها `?` واحدة انسان ما شغلهاش من terminal ودي بالظبط الحالة اللي تستاهل البص عليها لما تسأل مين على الجهاز  
ولو الخطوة التانية وريتك `tty` أو `pts` يبقى فيه حد عنده جلسة تفاعلية حقيقية والخطوة الأولى كان لازم توريه كمان  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

<!-- labcheck: not-reproducible -->

```
who
ps -eo user,tty,cmd | head -5
last -n 3 2>&1 | head -4
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
USER     TT       CMD
sandbox  ?        bwrap --unshare-all --die-with-parent --ro-bind / / --bind /home/sandbox/labcheck-xp1tb3we/tmp /tmp --dev /dev --proc /proc --bind /home/sandbox/labcheck-xp1tb3we /home/sandbox/labcheck-xp1tb3we --chdir /home/sandbox/labcheck-xp1tb3we bash --noprofile --norc -s
sandbox  ?        bash --noprofile --norc -s
sandbox  ?        ps -eo user,tty,cmd
sandbox  ?        head -5

wtmp begins Wed Dec 16 07:23:03 2026
```

اللي بتثبته إن محدش داخل وإن كل عملية ملهاش terminal وإن سجل الدخول ليه بداية تقدر تقراها  
واللي بيختلف عندك هل فيه حد داخل وإيه اللي قائمة العمليات بتوريه  

</details>
