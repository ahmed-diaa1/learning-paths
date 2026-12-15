# خريطة التغطية: لينكس

الملف ده بيقول كل موضوع في لينكس المفروض يكون في كورس كامل  
وفين كل موضوع متغطي في المستويات الخمسة  
واللي مالهوش فصل مكتوب هنا زي ما هو  
واللي ما اتشغّلش على الجهاز متعلم إنه نظري  

## إزاي اتبنت الخريطة

من مصادر منشورة اتقريت مش من الإحساس بالموضوع  
تسلسل أنظمة تشغيل جامعي كامل  
ومخططات الشهادات اللي بتحدد اللي المجال بيختبره  
وإطار العمل اللي بيسمي الشغل نفسه  

والقاعدة  
أي موضوع في اتنين مصادر وما ظهرش هنا يبقى فجوة  
والفجوة بتتكتب  

## المستويات الخمسة

| المستوى | القدرة اللي بتطلع بيها |
| --- | --- |
| 1 | تفتح terminal وتقرا المخرجات وتستخدم الأدوات |
| 2 | حد يقولك السيرفر وقع أو بطيء وانت توصل للسبب بالقياس |
| 3 | تشوف ضعف حقيقي في الجهاز وتثبته |
| 4 | تصلحه وتورّي قبل وبعد |
| 5 | تعمل التقييم كله وتكتب تقرير حد تاني ينفذ منه |

## الحالة

- موجود: الفصل بالشكل الكامل وبمخرجات حقيقية
- ضعيف: الفصل موجود بالشكل القديم المختصر
- ناقص: مالوش فصل
- نظري: شرح وتمرين بس ما اتشغّلش على الجهاز

## الخريطة

| # | الموضوع | المستوى | الفصل | الحالة | المصدر |
| --- | --- | --- | --- | --- | --- |
| 1 | الطرفية والأوامر الأساسية | 1 | 01-terminal.md | موجود | LFCS Essential Commands |
| 2 | الصلاحيات والملكية | 1 | 02-permissions.md | موجود | LFCS Users and Groups |
| 3 | العمليات | 1 | 03-processes.md | موجود | CS162 LEC 3 |
| 4 | المستخدمين والمجموعات | 1 | 04-users.md | موجود | Linux+ 2.0 |
| 5 | الحزم | 1 | 05-packages.md | موجود | Linux+ 1.0 |
| 6 | الخدمات و systemd | 1 | 06-systemd.md | موجود | LFCS Operations |
| 7 | التخزين من بره | 1 | 07-storage.md | موجود | LFCS Storage |
| 8 | معالجة النصوص | 1 | 08-text.md | موجود | Linux+ 3.0 |
| 9 | السكربتات | 1 | 09-scripting.md | موجود | Linux+ 3.0 |
| 10 | طريقة التشخيص | 1 | 10-troubleshooting.md | موجود | Linux+ 4.0 |
| 11 | الكيرنل وإصداره | 2 | 01-kernel.md | موجود | LFCS Operations |
| 12 | الذاكرة | 2 | 02-memory.md | موجود | CS162 LEC 14 |
| 13 | ملفات proc | 2 | 03-proc.md | موجود | LFCS Operations |
| 14 | التخزين بالتفصيل | 2 | 04-storage-deep.md | موجود | LFCS Storage |
| 15 | الـ load | 2 | 05-load.md | موجود | Linux+ 4.0 |
| 16 | الوقت الحقيقي ووقت المعالج | 2 | 06-real-time-vs-cpu-time.md | موجود | CS162 LEC 10 |
| 17 | خدمات من غير systemd | 2 | 07-services-without-systemd.md | موجود | LFCS Operations |
| 18 | كور واحد والتوازي | 2 | 08-one-core-parallelism.md | موجود | CS162 LEC 7 |
| 19 | الـ file descriptors | 2 | 09-file-descriptors.md | موجود | CS162 LEC 5 |
| 20 | الإشارات وكود الخروج | 2 | 10-signals-and-exit-codes.md | موجود | CS162 LEC 4 |
| 21 | الـ sysctl | 3 | 01-sysctl.md | ضعيف | Linux+ 1.0 |
| 22 | إحصاءات proc | 3 | 02-procstat.md | ضعيف | CS162 LEC 14 |
| 23 | الـ namespaces | 3 | 03-namespaces.md | ضعيف | Linux+ 3.0 |
| 24 | الحزم من جوه | 3 | 04-packages-inside.md | ضعيف | Linux+ 1.0 |
| 25 | الـ sar والأرشيف | 4 | 01-sar.md | ضعيف | Linux+ 4.0 |
| 26 | نفاد الذاكرة | 4 | 02-oom.md | ضعيف | CS162 LEC 16 |
| 27 | حدود الـ cgroup | 5 | 01-cgroup-limits.md | ضعيف | Linux+ 3.0 |
| 28 | حد الملفات المفتوحة | 5 | 02-open-file-limit.md | ضعيف | Linux+ 1.0 |
| 29 | الذاكرة لما تخلص | 5 | 03-memory-running-out.md | ضعيف | CS162 LEC 16 |
| 30 | القرص والكاش | 5 | 04-disk-and-cache.md | ضعيف | LFCS Storage |
| 31 | تقرا عملية | 5 | 05-read-a-process.md | ضعيف | CS162 LEC 3 |
| 32 | الوقت بييجي منين | 5 | 06-where-time-comes-from.md | ضعيف | Linux+ 4.0 |

## فجوات مالهاش فصل

| # | الموضوع | المصدر اللي بيطلبه | الحالة |
| --- | --- | --- | --- |
| 33 | إقلاع النظام والـ GRUB | LFCS Operations | ناقص |
| 34 | كتابة unit لـ systemd | LFCS Operations | ناقص |
| 35 | الـ journald واللوجات | Linux+ 1.0 | ناقص |
| 36 | تدوير اللوجات | Linux+ 1.0 | ناقص |
| 37 | LVM | LFCS Storage | ناقص |
| 38 | الـ RAID | LFCS Storage | ناقص |
| 39 | أنواع الملفات و fstab | LFCS Storage | ناقص |
| 40 | الحصص quotas | LFCS Storage | ناقص |
| 41 | NFS والمشاركة | LFCS Storage | ناقص |
| 42 | SELinux و AppArmor | Linux+ 2.0 | ناقص |
| 43 | الحاويات | Linux+ 3.0 | ناقص |
| 44 | Ansible والأتمتة | Linux+ 3.0 | ناقص |
| 45 | cron و at | LFCS Operations | ناقص |
| 46 | مزامنة الوقت | LFCS Operations | ناقص |
| 47 | إعداد الشبكة من الجهاز | LFCS Networking | ناقص |
| 48 | إعداد SSH server | Linux+ 2.0 | ناقص |
| 49 | sudo و PAM في لينكس | Linux+ 2.0 | ناقص |
| 50 | الـ kernel modules | LFCS Operations | ناقص |
| 51 | النسخ الاحتياطي والاسترجاع | Linux+ 1.0 | ناقص |
| 52 | أداء متقدم perf | Linux+ 4.0 | ناقص |
| 53 | المحاكاة الافتراضية | Linux+ 3.0 | ناقص |
| 54 | bash المتقدم | Linux+ 3.0 | ناقص |
| 55 | إدارة العمليات المتزامنة | CS162 LEC 8 | ناقص |

## مواضيع نظرية على الجهاز ده

| # | الموضوع | ليه نظري | التمرين اللي بتعمله عندك |
| --- | --- | --- | --- |
| 56 | الـ cgroup v2 من غير root | ما اقدرتش أعمل cgroup | تعمل cgroup وتحدد الذاكرة |
| 57 | الـ systemd كـ PID 1 | الجهاز مش بيشتغل بـ systemd | تشوف units على جهازك |
| 58 | strace | الأداة مش موجودة | تتبع syscall لعملية |
| 59 | إقلاع النظام | محتاج إعادة تشغيل | توقف خدمة وتشوف الأثر |
| 60 | الـ RAID و LVM | محتاج أقراص | تبني volume group على جهازك |

## المصادر

- CompTIA Linux+ XK0-005 Objectives: https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-linux-xk0-005-exam-objectives-(3-0).pdf
- CompTIA A+ 220-1102 Objectives: https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-a-220-1102-exam-objectives-(4-0).pdf
- LPI LFCS domains: https://www.stephane-robert.info/en/docs/linux/certifications/lfcs/essential-skills/
- Berkeley CS162 Operating Systems: https://cs162.org/
- MIT 6.033 Computer System Engineering: https://web.mit.edu/6.033/www/
- NIST NICE Framework: https://www.nist.gov/itl/applied-cybersecurity/nice/nice-framework-resource-center

## اللي الخريطة دي بتقوله بصراحة

الفجوات هنا في الحاجات اللي بتفرق في الشغل الحقيقي  
الـ LVM و RAID و SELinux و الحاويات و الأتمتة  
والخريطة بتتحدث مع كل مستوى بيتكتب  
