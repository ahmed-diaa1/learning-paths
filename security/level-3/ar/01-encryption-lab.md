# معمل الفصل 1: اقفل ملف وافتحه واقرا اللي كلمة المرور الغلط بتقوله

الفصل: [01-encryption.md](01-encryption.md)  

ده معمل الفصل الأول لوحده  
الوقت المتوقع ربع ساعة  

## اللي هتعمله

تشفر ملف صغير بكلمة مرور وتبص على اللي طلع وتفك تشفيره وبعدها تجرب كلمة مرور غلط وتقرا الفشل  

## اللي محتاجه

لينكس ومعاه `openssl`  
وما فيش حاجة محتاجة root  

## الخطوات

1 اكتب ملف واقفله

```
mkdir -p /tmp/lab/crypto && cd /tmp/lab/crypto
echo 'secret line' > plain.txt
openssl enc -aes-256-cbc -pbkdf2 -salt -in plain.txt -out enc.bin -pass pass:hunter2
ls -l plain.txt enc.bin
```

2 افتحه بكلمة المرور الصح

```
openssl enc -d -aes-256-cbc -pbkdf2 -in enc.bin -pass pass:hunter2
```

3 افتحه بالغلط

```
openssl enc -d -aes-256-cbc -pbkdf2 -in enc.bin -pass pass:wrong 2>&1 | head -2
```

## علامة النجاح

الخطوة الأولى ما بتطبعش حاجة وبتسيب ملف 32 بايت لدخل 12 بايت لأن الملح والحشو بيتزادوا  
والتانية بتطبع `secret line`  
والتالتة بتطبع `bad decrypt` وسطر خطأ بيسمي فحص الحشو  

والفشل في الخطوة التالتة هو الدرس كله مفيش طلب كلمة مرور ومفيش كلمة مرور غلط فيه فك تشفير طلع بايتات مش حشو صحيح  
ومعناه إن كلمة المرور الغلط بتتكشف بفحص على النتيجة مش بفحص على كلمة المرور ونفس الحكاية في أي نظام بيعمل كده  
ولو الخطوة التالتة طبعت حاجة بدل ما تفشل يبقى `openssl` عندك قديم كفاية إنه يعدي الفحص والملف هيتفك لخربطة في السكوت  

## صحح لنفسك

<details>
<summary>الإجابة</summary>

<!-- labcheck: volatile -->

```
openssl enc -aes-256-cbc -pbkdf2 -salt -in plain.txt -out enc.bin -pass pass:hunter2
openssl enc -d -aes-256-cbc -pbkdf2 -in enc.bin -pass pass:hunter2
openssl enc -d -aes-256-cbc -pbkdf2 -in enc.bin -pass pass:wrong 2>&1 | head -2
```

المخرجات الحقيقية من الجهاز اللي شغّلت عليه

الناتج ده بيعتمد على الجهاز اللي اتسجل عليه فالأرقام و الأحجام و التوقيت بتختلف من جهاز لجهاز

```
secret line
bad decrypt
80EB80A8267F0000:error:1C800064:Provider routines:ossl_cipher_unpadblock:bad decrypt:../providers/implementations/ciphers/ciphercommon_block.c:124:
```

اللي بتثبته إن النص المشفر أطول من العادي بالتصميم وإن كلمة المرور الصح بترجع نفس البايتات وإن الغلط بتتكشف بفحص الحشو مش بمعرفة كلمة المرور  
واللي بيختلف عندك حجم الملف المشفر وصياغة الخطأ  

</details>
