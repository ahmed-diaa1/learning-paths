# معمل الفصل 8: بصمة ووقّع وتحقق وبايت واحد بيتغير

الفصل: [08-crypto-in-your-hands.md](08-crypto-in-your-hands.md)  

ده معمل الفصل التامن لوحده  
الوقت المتوقع تلتمنية  

## اللي هتعمله

تعمل زوج مفاتيح وتاخد بصمة قصيرة للنص العام وتوقّع ملف وتتحقق منه وبعدها تغير بايت واحد وتتحقق تاني  
الدورة كلها على جهازك ومفيش حاجة محتاج تثق فيا عشانها  

## اللي محتاجه

لينكس ومعاه `openssl` و `sha256sum`  
وما فيش حاجة محتاجة root  

## الخطوات

1 مفتاح وبصمته

```
mkdir -p /tmp/lab/crypto2 && cd /tmp/lab/crypto2
openssl genpkey -algorithm ed25519 -out priv.pem 2>/dev/null
openssl pkey -in priv.pem -pubout -out pub.pem
sha256sum pub.pem | cut -c1-32
```

2 وقّع ملف واحد

```
echo 'agreed' > contract.txt
openssl pkeyutl -sign -inkey priv.pem -rawin -in contract.txt -out sig.bin
ls -l contract.txt sig.bin
```

3 تحقق وغير بايت وتحقق تاني

```
openssl pkeyutl -verify -pubin -inkey pub.pem -rawin -in contract.txt -sigfile sig.bin
echo ' ' >> contract.txt
openssl pkeyutl -verify -pubin -inkey pub.pem -rawin -in contract.txt -sigfile sig.bin; echo "exit=$?"
```

## علامة النجاح

الخطوة الأولى بتطبع أول 32 حرف من بصمة مفتاحك العام وهي البصمة اللي تقراها بصوت عالي لحد  
والتانية بتوري ملف الرسالة وتوقيع 64 بايت  
والتالتة بتطبع `Signature Verified Successfully` وبعدها `Signature Verification Failure` وبعدها بتطلع بكود `1`  

والبصمة بتسمي المفتاح والتوقيع بيربط المفتاح بالبايتات دي والتحقق بيحصل بالنص العام بس  
وزيادة مسافة واحدة كفت تكسره ودي الخاصية اللي تخلي ده يستاهل الاستخدام مفيش تغيير صغير  
ولو وقعت تاني بعد التغيير التحقق بينجح لأن التوقيع بقى بيغطي البايتات الجديدة وده الفرق بين ملف مكسور وملف جديد  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

```
openssl pkeyutl -verify -pubin -inkey pub.pem -rawin -in contract.txt -sigfile sig.bin
echo ' ' >> contract.txt
openssl pkeyutl -verify -pubin -inkey pub.pem -rawin -in contract.txt -sigfile sig.bin; echo "exit=$?"
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

```
Signature Verified Successfully
Signature Verification Failure
exit=1
```

اللي بتثبته إن البصمة بتسمي مفتاح وإن التوقيع بيربط مفتاح ببايتات وإن بايت واحد هو الهامش كله  
واللي بيختلف عندك البصمة وبايتات التوقيع  

</details>
