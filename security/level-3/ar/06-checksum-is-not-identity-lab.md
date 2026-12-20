# معمل الفصل 6: البصمة والتوقيع مش نفس الادعاء

الفصل: [06-checksum-is-not-identity.md](06-checksum-is-not-identity.md)  

ده معمل الفصل السادس لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تعمل بصمة لملف وبعدها توقّع نفس الملف بمفتاح بتعمله وبعدها تغير بايت واحد وتشوف أنهي فحص من الاتنين لسه بينجح  

## اللي محتاجه

لينكس ومعاه `openssl` و `sha256sum`  
وما فيش حاجة محتاجة root  

## الخطوات

1 بصمة أي حد يقدر يحسبها

```
mkdir -p /tmp/lab/sig && cd /tmp/lab/sig
echo 'message' > msg.txt
sha256sum msg.txt
```

2 مفتاح وتوقيع مفيش حد يقدر يعملهم غير صاحب المفتاح

```
openssl genpkey -algorithm ed25519 -out priv.pem 2>/dev/null
openssl pkey -in priv.pem -pubout -out pub.pem
openssl pkeyutl -sign -inkey priv.pem -rawin -in msg.txt -out sig.bin
ls -l sig.bin
```

3 تحقق وبعدها غير بايت واحد وتحقق تاني

```
openssl pkeyutl -verify -pubin -inkey pub.pem -rawin -in msg.txt -sigfile sig.bin
echo tampered >> msg.txt
openssl pkeyutl -verify -pubin -inkey pub.pem -rawin -in msg.txt -sigfile sig.bin; echo "exit=$?"
```

## علامة النجاح

الخطوة الأولى بتطبع سطر بصمة واحد وانت تقدر تطلع نفس السطر على أي جهاز من غير أي مفتاح  
والتانية بتطبع ملف التوقيع و64 بايت هنا  
والتالتة بتطبع `Signature Verified Successfully` الأول وبعدها `Signature Verification Failure` وبتطلع بكود `1`  

والفرق هو الفصل كله البصمة بتقولك البايتات اتغيرت ولا لأ من بعد ما حد حسبها والتوقيع بيقولك مين حسبها  
والبصمة اللي بتيجي مع الملف ما بتثبتش مين بعته لأن أي حد يغير الملف يقدر يغير البصمة كمان  
ولو التحقق الأول في الخطوة التالتة فشل يبقى `openssl` عندك ما بيدعمش `-rawin` لنوع المفتاح ده و`openssl dgst -sign` بيعمل نفس الشغل  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
sha256sum msg.txt
openssl pkeyutl -verify -pubin -inkey pub.pem -rawin -in msg.txt -sigfile sig.bin
echo tampered >> msg.txt
openssl pkeyutl -verify -pubin -inkey pub.pem -rawin -in msg.txt -sigfile sig.bin; echo "exit=$?"
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
05e3255edffe8f8a800371b60628d04410c2a86de382e96c14654575d90ad8b3  msg.txt
Signature Verification Failure
Signature Verification Failure
exit=1
```

اللي بتثبته إن البصمة فحص أي حد يعمله وإن التوقيع فحص صاحب المفتاح بس يعمله وإن بايت واحد بيقطع الاتنين  
واللي بيختلف عندك البصمة وبايتات التوقيع ومش الرسالتين  

</details>
