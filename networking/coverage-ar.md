# خريطة التغطية: الشبكات

الملف ده بيقول كل موضوع في الشبكات المفروض يكون في كورس كامل  
وفين كل موضوع متغطي في المستويات الخمسة  
والحاجات اللي لسه مالهاش فصل بتتكتب هنا زي ما هي  
والحاجات اللي ما قدرتش أشغلها على الجهاز اللي بكتب عليه متعلمة إنها نظرية  

## إزاي اتبنت الخريطة

مش من إحساسي بالموضوع  
اتبننت من مصادر منشورة اتقريت فعلًا  
منها تسلسل جامعي في الشبكات وتسلسل أنظمة تشغيل وتسلسل أمن  
ومنها مخططات الشهادات اللي بتحدد اللي المجال بيختبره  
ومنها إطار العمل اللي بيسمي الشغل نفسه مش التقنية  

والقاعدة اللي مشيت عليها  
أي موضوع ظهر في اتنين من المصادر وما ظهرش في الخريطة يبقى فجوة  
والفجوة بتتكتب مش بتتخبي  

## المستويات الخمسة

| المستوى | القدرة اللي بتطلع بيها |
| --- | --- |
| 1 | تفتح terminal وتقرا المخرجات وتستخدم الأدوات |
| 2 | حد يقولك الموقع بطيء أو السيرفر وقع وانت توصل للسبب بالقياس |
| 3 | تشوف ضعف حقيقي في جهاز أو شبكة وتثبته |
| 4 | تصلح الضعف وتورّي قبل وبعد |
| 5 | تعمل التقييم كله وتكتب تقرير حد تاني يقدر ينفذ منه |

## الحالة

- موجود: الفصل مكتوب بالشكل الكامل وبمخرجات حقيقية
- ضعيف: الفصل موجود بس لسه بالشكل القديم المختصر
- ناقص: مالوش فصل خالص
- نظري: متغطي بالشرح والتمرين بس ما اتشغّلش على الجهاز

## الخريطة

| # | الموضوع | المستوى | الفصل | الحالة | المصدر |
| --- | --- | --- | --- | --- | --- |
| 1 | الطبقات والموديل | 1 | 01-layers.md | موجود | N+ 1.1 |
| 2 | عنوان IP والـ subnet | 1 | 02-ip-and-subnets.md | موجود | CCNA 1.6 |
| 3 | الـ ARP والـ MAC | 1 | 03-arp.md | موجود | N+ 1.4 |
| 4 | الـ routing والـ NAT | 1 | 04-routing-and-nat.md | موجود | CCNA 3.1 |
| 5 | TCP و UDP والـ ports | 1 | 05-tcp-udp-ports.md | موجود | CCNA 1.5 |
| 6 | DNS من بره | 1 | 06-dns.md | موجود | N+ 1.6 |
| 7 | HTTP و TLS من بره | 1 | 07-http-tls.md | موجود | N+ 1.7 |
| 8 | طريقة التشخيص من الأول | 1 | 08-troubleshooting.md | موجود | N+ 5.0 |
| 9 | TCP من جوه والـ window | 2 | 01-tcp-inside.md | موجود | CS144 |
| 10 | DNS بالتفصيل والـ recursion | 2 | 02-dns-deep.md | موجود | CS144 |
| 11 | قياس الوقت في كل خطوة | 2 | 03-timing.md | موجود | N+ 5.0 |
| 12 | سلسلة الشهادة في TLS | 2 | 04-chain.md | موجود | 6.858 LEC 17 |
| 13 | IPv6 | 2 | 05-ipv6.md | موجود | CCNA 1.8 |
| 14 | تحويل الـ ports | 2 | 06-port-forwarding.md | موجود | N+ 1.4 |
| 15 | الفلترة والـ firewall | 2 | 07-filtering.md | موجود | N+ 4.0 |
| 16 | ترياج متقدم | 2 | 08-advanced-triage.md | موجود | N+ 5.0 |
| 17 | وقت الصفحة مقسوم | 2 | 09-page-time-broken-down.md | موجود | N+ 5.0 |
| 18 | إعادة استخدام الاتصال | 2 | 10-connection-reuse.md | موجود | CS144 |
| 19 | الـ TLS handshake خطوة خطوة | 3 | 01-tls-handshake.md | ضعيف | 6.858 LEC 16 |
| 20 | العدادات في الشبكة | 3 | 02-counters.md | ضعيف | N+ 3.0 |
| 21 | القياس اللي يثبت ضعف | 3 | 03-measuring.md | ضعيف | N+ 5.0 |
| 22 | نفس الاسم على أكتر من سيرفر | 3 | 04-same-name.md | ضعيف | CS144 |
| 23 | الـ cookies | 3 | 05-cookies.md | ضعيف | 6.858 LEC 13 |
| 24 | الضغط والكاش | 3 | 06-compression-and-cache.md | ضعيف | N+ 1.7 |
| 25 | هيدرز المتصفح | 3 | 07-browser-headers.md | ضعيف | 6.858 LEC 13 |
| 26 | جسم الطلب | 3 | 08-request-bodies.md | ضعيف | 6.858 LEC 13 |
| 27 | الاسم والـ vhost | 4 | 01-sni-vhost.md | ضعيف | CS144 |
| 28 | MTU و MSS | 4 | 02-mtu-mss.md | ضعيف | CCNA 1.4 |
| 29 | التزامن والتحميل | 4 | 03-concurrency.md | ضعيف | N+ 2.0 |
| 30 | سلسلة DNS كاملة | 5 | 01-dns-chain.md | ضعيف | CS144 |
| 31 | الاقتطاع في DNS | 5 | 02-truncation.md | ضعيف | CS144 |
| 32 | الوقت قبل أول بايت | 5 | 03-time-before-first-byte.md | ضعيف | N+ 5.0 |
| 33 | مين بيشوف استعلامك | 5 | 04-who-sees-your-query.md | ضعيف | 6.858 LEC 15 |
| 34 | فحص port من غير scanner | 5 | 05-port-check-without-a-scanner.md | ضعيف | N+ 5.0 |
| 35 | ping لما يسكت | 5 | 06-ping-silent-failure.md | ضعيف | N+ 5.0 |
| 36 | الـ VLAN على نفس الرابط | 3 | 09-vlan.md | موجود | CCNA 2.1 |
| 37 | الـ trunk بين طرفين | 3 | 10-trunk.md | موجود | CCNA 2.2 |

## مواضيع نظرية على الجهاز ده

| # | الموضوع | ليه نظري | التمرين اللي بتعمله عندك |
| --- | --- | --- | --- |
| 54 | تحليل capture بالـ tcpdump | الأداة مش موجودة على الجهاز | تفتح capture على جهازك وتقرا أول تلات حزم |
| 55 | الـ traceroute و mtr | الـ ICMP محجوب على الجهاز | تشغل mtr على جهازك وتقارن المسار |
| 56 | قياس السرعة بـ iperf | محتاج طرفين | تشغل iperf بين جهازين عندك |
| 57 | الـ VLAN والـ switch | محتاج سويتش | تعمل VLAN على سويتش عندك أو محاكي |
| 58 | الـ firewall بالـ iptables | محتاج root | تكتب قاعدة وتحاول تعديها |

## التغطية لكل شهادة

الجدول ده بيعد الأهداف المرقمة من ملف الشهادة نفسه مش من الذاكرة  
والعد بيتم بسكربت على النص المستخرج من PDF الناشر  
والهدف بيتحسب مغطى لو فيه فصل بيدرسه بأمر ومخرجات حقيقية  
ولو الهدف مذكور بس من غير فصل يبقى ناقص ومكتوب برقمه  

| الشهادة | المغطى | الإجمالي | النسبة | الأرقام الناقصة |
| --- | --- | --- | --- | --- |
| CCNA 200-301 | 14 | 53 | 26% | 1.1 1.2 1.3 1.4 1.11 1.12 1.13 2.3 2.4 2.5 2.6 2.7 2.8 2.9 3.4 3.5 4.2 4.3 4.4 4.5 4.6 4.7 4.8 4.9 5.2 5.3 5.4 5.5 5.7 5.8 5.9 5.10 6.1 6.2 6.3 6.4 6.5 6.6 6.7 |
| Network+ N10-009 | 12 | 25 | 48% | 1.2 1.3 1.5 1.6 1.8 2.2 2.3 2.4 3.1 3.2 3.3 3.5 5.2 |

الخلاصة في سطر واحد  
الشبكات: 26 هدف من 78 هدف في المخططين  

واللي بيشرح النسبة دي  
الفصول الحالية مبنية حوالين التشخيص والقياس  
والجزء اللي ناقص هو الجزء اللي بيتدرس في معمل بسويتشات وراوترات  
الـ VLAN والـ OSPF والـ wireless و الأتمتة  
وده مكتوب في الفجوات فوق برقم الهدف  

والشهادات التانية  
لينكس بلس و LPIC-1 بيتعدوا في خريطة لينكس و Security+ في خريطة الأمن  
وكل جدول فيهم بيقول قايمة أهدافه جاية من أنهي مستند وبيسمي الأرقام اللي المسار ما بيغطيهاش  

## فجوات مالهاش فصل

| # | الموضوع | المصدر اللي بيطلبه | الحالة |
| --- | --- | --- | --- |
| 38 | EtherChannel | CCNA 2.4 | ناقص |
| 39 | الـ wireless والـ 802.11 | CCNA 1.11 | ناقص |
| 40 | الـ routing الديناميكي و OSPF | CCNA 3.4 | ناقص |
| 41 | أول hop redundancy | CCNA 3.5 | ناقص |
| 42 | DHCP من أوله لآخره | CCNA 4.6 | ناقص |
| 43 | QoS | CCNA 4.7 | ناقص |
| 44 | SNMP و syslog والـ flow | CCNA 4.4 | ناقص |
| 45 | load balancer و CDN | N+ 1.2 | ناقص |
| 46 | VPN و IPsec | CCNA 5.5 | ناقص |
| 47 | شبكات الـ cloud والـ VPC | N+ 1.3 | ناقص |
| 48 | الأتمتة والـ API والـ JSON | CCNA 6.5 | ناقص |
| 49 | SDN والـ controller | CCNA 6.3 | ناقص |
| 50 | تقسيم الشبكة والـ segmentation | N+ 4.0 | ناقص |
| 51 | HTTP/3 و QUIC | CS144 | ناقص |
| 52 | DNSSEC و DoH و DoT | 6.858 LEC 15 | ناقص |
| 53 | الكابلات والفيزيائي | CCNA 1.3 | ناقص |

## المصادر

- Cisco CCNA 200-301 Exam Topics: https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301-CCNA-v1.1.pdf
- CompTIA Network+ N10-009 Objectives: https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-(4-0)-(1).pdf
- CompTIA Security+ SY0-701 Objectives: https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-security-sy0-701-exam-objectives-(6-0).pdf
- CompTIA Linux+ XK0-005 Objectives: https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-linux-xk0-005-exam-objectives-(3-0).pdf
- LPI LFCS domains: https://www.stephane-robert.info/en/docs/linux/certifications/lfcs/essential-skills/
- Stanford CS144 Introduction to Computer Networking: https://cs144.github.io/
- MIT 6.033 Computer System Engineering: https://web.mit.edu/6.033/www/
- MIT 6.858 Computer Systems Security: https://css.csail.mit.edu/6.858/
- Berkeley CS162 Operating Systems: https://cs162.org/
- OffSec PEN-200: https://www.offsec.com/courses/pen-200/
- TCM PNPT: https://certifications.tcm-sec.com/pnpt/
- NIST NICE Framework: https://www.nist.gov/itl/applied-cybersecurity/nice/nice-framework-resource-center

## اللي الخريطة دي بتقوله بصراحة

الخريطة دي هي الطريق نفسه  
من فوق المستويات الخمسة وقدرتها  
وبعدها اللي اتغطى فعلًا بأمر ومخرجات  
وبعدها الأرقام اللي بتخلي الوعد قابل للفحص  
وفي الآخر لستة الشغل اللي لسه  
واللي بيتكتب منها بيتشال من اللستة ويظهر فوق  
