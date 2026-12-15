# مسارات التعلم

تلات مسارات في مكان واحد  
الشبكات ولينكس والأمن  
وكل مسار فيه خمس مستويات بالترتيب  

وكل مستوى موجود بالعربي والإنجليزي  
والعربي هو الأصل والإنجليزي مرايته مش ترجمة حرفية  

## الشكل

```
networking/
  level-1/ar  level-1/en
  level-2/ar  level-2/en
  level-3/ar  level-3/en
  level-4/ar  level-4/en
  level-5/ar  level-5/en
linux/
  ...
security/
  ...
```

## الخمس مستويات

كل مستوى معرّف بالقدرة اللي بتطلع بيها مش بعدد الفصول  
الأول: تقدر تفتح terminal وتقرا المخرجات وتستخدم الأدوات  
التاني: حد يقولك الموقع بطيء أو السيرفر وقع وانت توصل للسبب بالقياس  
التالت: تشوف ضعف حقيقي في جهاز أو شبكة وتثبته  
الرابع: تصلحه وتورّي قبل وبعد  
الخامس: تعمل التقييم كله وتكتب تقرير حد تاني يقدر ينفذ منه  

## خريطة التغطية

كل موضوع في كل مادة له ملف بيقول فين متغطي وفين لسه فجوة  
والفجوة بتتكتب مش بتتخبي  

- الشبكات: [coverage-ar.md](networking/coverage-ar.md)
- لينكس: [coverage-ar.md](linux/coverage-ar.md)
- الأمن: [coverage-ar.md](security/coverage-ar.md)

## الترتيب اللي بتحتاجه

المستوى الأول في أي مسار بيبدأ من الصفر تماماً  
واللي بعد كده بيدخل جوه الآلية ويقيس ويقرا الأرقام  

ولو انت بتبدأ من الأول خد المسارات بالترتيب  
الشبكات بعدها لينكس بعدها الأمن  
لأن كل واحد فيهم بيستخدم اللي قبله  

ولو انت عارف الأساسيات تقدر تبدأ من المستوى التاني في أي مسار  
المستويات مكتوبة بحيث كل واحد يبقى مقروء لوحده  

## المخرجات في كل فصل

كل أمر في الفصول دي مخرجاته حقيقية من جهاز شغّلت عليه  
وأي حتة ما قدرتش أشغّلها مكتوب فيها إنها ما اشتغلتش وليه  
وما فيش مخرج متخيل في أي فصل  

## إزاي تستخدمه

اقرا الفصل كله قبل التمرين  
والتمرين خطوات كاملة  
الأمر وكل جزء فيه بيعمل إيه والمخرجات واللي المخرجات دي بتثبته  

ولو المخرجات اختلفت عندك في سطر بيقولك أنهي جزء هيتغير وليه  

## Coverage maps

Every topic in every subject has a map saying where it is covered and where the gap still is  
And the gap is written down rather than hidden  

- Networking: [coverage-en.md](networking/coverage-en.md)
- Linux: [coverage-en.md](linux/coverage-en.md)
- Security: [coverage-en.md](security/coverage-en.md)

## English

Three paths in one place: networking, Linux and security  
Each path runs level 1 to level 5 in order  

Every level exists in Arabic and in English  
The Arabic is the original, the English is its mirror, written as English rather than translated word for word  

Layout is one folder per subject, the levels inside it, and `ar` and `en` inside each level  

```
networking/level-1/ar  networking/level-1/en
linux/level-1/ar       linux/level-1/en
security/level-1/ar    security/level-1/en
```

Level one of each path starts from nothing at all  
Later levels open the machinery and measure it  

Every command in these chapters has real output from a machine it was run on  
Where something could not be run, the chapter says so and says why  
No invented output appears in any chapter  

Read a whole chapter before the exercise  
Each exercise is a full sequence: the command, what every part does, the output, and what that output proves  
Where your output differs, a line tells you which part changes and why  
