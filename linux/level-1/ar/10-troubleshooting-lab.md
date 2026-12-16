# معمل الفصل 10: الخدمة مش بتقوم وأربع طبقات بيقولوا ليه

الفصل: [10-troubleshooting.md](10-troubleshooting.md)  

ده معمل الفصل العاشر لوحده  
مش محتاج الفصول اللي بعده  
الوقت المتوقع تلتمنية  

## اللي هتعمله

تكسر حاجة بنفسك عن قصد وهي منفذ ماسكه عملية تانية  
وبعدها تنزل السلم من فوق طبقة طبقة وتقف عند أول طبقة بتجاوب  
والهدف مش الحل الهدف هو الترتيب  

## اللي محتاجه

لينكس ومعاه `python3` و `ss` و `kill` و `cat`  
وما فيش حاجة محتاجة root  

## الخطوات

1 اكتب برنامجين صغيرين واحد بيمسك منفذ وواحد عايزه

```
mkdir -p /tmp/lab/svc && cd /tmp/lab/svc
printf 'import socket, time\ns = socket.socket()\ns.bind(("127.0.0.1", 18080))\ns.listen(5)\nprint("holding 18080", flush=True)\ntime.sleep(60)\n' > hold.py
printf 'import socket\ns = socket.socket()\ns.bind(("127.0.0.1", 18080))\ns.listen(5)\nprint("service up", flush=True)\n' > svc.py
```

2 شغّل اللي بيمسك المنفذ وخد بالك من رقمه

```
python3 hold.py > hold.out 2>&1 &
HOLD=$!
sleep 1
echo "holder=$HOLD"
```

3 الطبقة الأولى: الخدمة شغالة ولا لأ

```
python3 svc.py 2> err.log
echo "exit=$?"
```

4 الطبقة التانية: قالت إيه

```
cat err.log
```

5 الطبقة التالتة: مين ماسك المنفذ

```
ss -ltnp | grep 18080
```

6 شيل اللي ماسكه وجرب تاني

```
kill "$HOLD"
sleep 1
python3 svc.py &
sleep 1
ss -ltn | grep 18080
```

## علامة النجاح

الخطوة التالتة بتطلع بكود `1` وما بتطبعش حاجة على الشاشة لأن الخطأ راح للملف  
والرابعة بتوريك traceback من بايثون آخر سطر فيه `OSError: [Errno 98] Address already in use`  
والخامسة بتوريك socket واحد سامع على `127.0.0.1:18080` مع اسم عملية ورقم عملية والرقم ده هو اللي ماسك المنفذ  
والسادسة بتطبع `service up` وسطر سامع واحد برقم عملية مختلف  

ولو الخطوة الخامسة ما طبعتش حاجة والرابعة لسه بتقول إن العنوان مستخدم  
يبقى المنفذ ماسكه عملية انت ما تقدرش تشوفها و`ss -ltnp` من غير صلاحية بيخبي المالك ودي في نفسها نتيجة  
ولو الخطوة السادسة لسه بتفشل يبقى الـ socket القديم لسه في الجدول و`ss -ltn` بيقولك هو سامع ولا في حالة تانية  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
python3 hold.py > hold.out 2>&1 &
HOLD=$!
sleep 1
ss -ltnp | grep 18080
python3 svc.py 2> err.log; echo "exit=$?"
cat err.log
kill "$HOLD"; sleep 1
python3 svc.py & sleep 1; ss -ltn | grep 18080
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
LISTEN 0      5          127.0.0.1:18080      0.0.0.0:*    users:(("python3",pid=1810,fd=4))
svc exit=1
Traceback (most recent call last):
  File "/tmp/lab/svc/svc.py", line 3, in <module>
    s.bind(("127.0.0.1", 18080))
OSError: [Errno 98] Address already in use
service up
```

اللي بتثبته إن أربع طبقات بتجاوب على أربع أسئلة مختلفة وإن الطبقة التانية سمّت السبب والتالتة سمّت المالك فمحدش احتاج يخمن  
واللي بيختلف عندك أرقام العمليات وصياغة الـ traceback لو بايثون عندك أقدم  

</details>
