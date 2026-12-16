# معمل الفصل 6: خدمة المفروض إنها قايمة ومش قايمة

الفصل: [06-systemd.md](06-systemd.md)  

ده معمل الفصل السادس لوحده  
مش محتاج الفصول اللي بعده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تسأل مدير الخدمات عن خدمة واحدة بتلات طرق  
وتقرا ملف الـ unit اللي بيوصفها وهو ملف نصي عادي  
وتتعلم تفرق بين شغالة ومفعّلة لأن الاتنين دول هما اللي أكتر مشاكل الخدمات بتلف حواليهم  

## اللي محتاجه

جهاز systemd هو الـ init فيه وده حال أغلب توزيعات لينكس  
ولو systemd مش شغال زي الجهاز اللي بكتب منه تفضل تعمل خطوات ملف الـ unit والباقي مكتوب لك  

## الخطوات

1 اسأل عن خدمة

```
systemctl status ssh | head -5
```

2 اسأل بتقوم مع الجهاز ولا لأ

```
systemctl is-enabled ssh
```

3 اطلب من الـ journal آخر سطورها

```
journalctl -u ssh -n 5
```

4 اقرا ملف الـ unit نفسه وهو ملف نصي عادي حتى لو المدير مش شغال

```
sed -n '1,8p' /lib/systemd/system/apparmor.service
```

5 على جهازك لما الخدمة تكون قايمة قارن الكلمتين اللي بيتشابهوا

```
systemctl is-active ssh
systemctl is-enabled ssh
```

## علامة النجاح

على جهاز فيه systemd الخطوة الأولى بتطبع تلات سطور تستاهل القراية سطر `Loaded:` فيه مسار ملف الـ unit وهل هو مفعّل وسطر `Active:` فيه الحالة وقد إيه وهي كده وسطر `Main PID:` فيه رقم العملية  
والتانية بتطبع `enabled` أو `disabled`  
والرابعة بتطبع قسم `[Unit]` وفيه `Description=` وسطور الترتيب  
والخامسة بتطبع `active` وبعدها `enabled` والاتنين ممكن يختلفوا لأن خدمة ممكن تبقى شغالة دلوقتي وما ترجعش بعد الـ reboot  

على الجهاز اللي شغّلت عليه systemd مش هو الـ init فالخطوات من واحد لتلاتة والخامسة بتطبع فشلها مش حالة  
وده الفشل زي ما طلع

```
System has not been booted with systemd as init system (PID 1). Can't operate.
Failed to connect to bus: Host is down
Failed to get unit file state for ssh.service: No such file or directory
No journal files were found.
-- No entries --
```

الفشل ده هو نفسه درس الفصل لأن الأمر client بيكلم مدير على socket ولما المدير يغيب الـ client بيقول كده بدل ما يخمن  
ولو شفت ده على جهاز كنت متوقع فيه systemd فالسؤال هو مين PID 1 والأمر `ps -p 1 -o comm=` بيجاوب  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
systemctl status ssh 2>&1 | head -3
systemctl is-enabled ssh 2>&1 | head -2
journalctl -u ssh -n 2 2>&1 | head -2
sed -n '1,8p' /lib/systemd/system/apparmor.service
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
System has not been booted with systemd as init system (PID 1). Can't operate.
Failed to connect to bus: Host is down
Failed to get unit file state for ssh.service: No such file or directory
No journal files were found.
-- No entries --
[Unit]
Description=Load AppArmor profiles
DefaultDependencies=no
Before=sysinit.target
After=local-fs.target
After=systemd-journald-audit.socket
RequiresMountsFor=/var/cache/apparmor
AssertPathIsReadWrite=/sys/kernel/security/apparmor/.load
```

اللي بتثبته إن ملف الـ unit بيانات تقدر تقراها من غير أي daemon وإن فشل الـ client بيقولك أنهي طبقة ناقصة  
واللي بيختلف عندك لو systemd شغال هناك هتشوف حالة بدل الفشل والحالة دي هي اللي الفصل بيعلمك تقراها  

</details>
