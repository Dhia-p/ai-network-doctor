# دليل البدء السريع — AI Network Doctor 🎯
**المطور: م. ضياء صادقعباس — مهندس اتصالات وشبكات**

---

## 📥 الملف الذي حصلت عليه

`ai_network_doctor.zip` — يحتوي على كل ملفات المشروع (Python + KV + build config).

> ⚠️ **مهم:** لم يتم بناء ملف APK بعد. أنت الآن تملك **الكود المصدري الكامل**، وهو جاهز للبناء حتى يصير تطبيق Android.

---

## 🎯 ماذا تفعل الآن؟ اختر طريقتك:

### 🅰️ تجربة سريعة على الكمبيوتر (5 دقائق للمعاينة)

```bash
# 1. استخرج الملف المضغوط
unzip ai_network_doctor.zip
cd ai_network_doctor

# 2. ثبّت المكتبات
pip install -r requirements.txt

# 3. شغّل التطبيق للمعاينة
python main.py
```

✅ ستظهر واجهة التطبيق كاملة على شاشة الكمبيوتر، مع بيانات تجريبية.

---

### 🅱️ بناء ملف APK لنظام Android (للنشر على Play Store)

**هذا هو المسار الجاد لإنتاج تطبيق فعلي.**

#### المتطلبات الأساسية:

| المتطلب | لماذا؟ | كيف تجلبه؟ |
|---------|--------|------------|
| **Linux أو macOS أو WSL** | Buildozer لا يعمل على Windows أصلي | استخدم WSL على Windows |
| **Python 3.10+** | تشغيل Buildozer | https://python.org |
| **Java JDK 17** | بناء Android | `sudo apt install openjdk-17-jdk` |
| **Android SDK** | هدف البناء | من Android Studio أو `cmdline-tools` |
| **Buildozer** | أداة البناء | `pip install buildozer` |

#### خطوات البناء:

```bash
# 0. افتح الترمنال داخل مجلد المشروع
cd ai_network_doctor

# 1. ثبّت Buildozer
pip install buildozer cython==0.29.36

# 2. اضبط مسارات Android SDK مرة واحدة
export ANDROIDSDK=$HOME/Android/Sdk
export PATH=$PATH:$ANDROIDSDK/cmdline-tools/latest/bin:$ANDROIDSDK/platform-tools

# 3. (اختياري) ضع الأيقونات في مجلد assets/
#    - icon.png (512×512)
#    - presplash.png (1242×2208)
#    - icon_adaptive.png (432×432)

# 4. ابدأ البناء — الزمن الأول قد يستغرق 20-40 دقيقة
buildozer -v android debug

# بعد نجاح البناء ستجد:
ls bin/
# → ai_network_doctor-1.0.0-debug.apk  ✅ جاهز للاختبار
```

#### اختبار الـ APK على جهاز Android:

```bash
# وصّل جهازك بكابل USB وفعّل "USB Debugging"
adb devices
adb install bin/ai_network_doctor-1.0.0-debug.apk
```

افتح التطبيق من قائمة التطبيقات على الجهاز، وامنح الأذونات عند الطلب.

---

### 🅲️ بناء ملف AAB للنشر على Google Play

```bash
# 1. أنشئ مفتاح التوقيع (مرة واحدة فقط — احتفظ به!)
keytool -genkeypair -v -keystore release.jks -alias ainw \
        -keyalg RSA -keysize 2048 -validity 10000

# 2. أضف بيانات المفتاح إلى buildozer.spec
#    افتح buildozer.spec وعدّل:
#    android.release_keystore = /home/user/release.jks
#    android.release_keystore_password = كلمة-المرور
#    android.release_keystore_alias = ainw

# 3. ابنِ AAB
buildozer android release
buildozer android aab

# → bin/ai_network_doctor-1.0.0.aab  ✅ جاهز لـ Google Play
```

📤 **رفع على Google Play:**
1. ادخل لـ [Play Console](https://play.google.com/console)
2. أنشئ تطبيق جديد باسم "AI Network Doctor"
3. ارفع ملف `.aab` من `bin/`
4. املأ الوصف، الصور، سياسة الخصوصية
5. أرسل للمراجعة

> التفاصيل الكاملة في ملف `PLAY_STORE_CHECKLIST.md` داخل المشروع.

---

## 📂 بنية المشروع — أين تجد ماذا؟

```
ai_network_doctor/
├── 📄 main.py                  ← نقطة التشغيل
├── 📄 app.py                   ← إعدادات التطبيق والثيم
├── 📄 buildozer.spec           ← إعدادات بناء Android
├── 📄 requirements.txt
│
├── 📁 core/                    ← المنطق الأساسي
│   ├── diagnostics.py          ← قياس الشبكة الحقيقي (RSSI, ping, speed)
│   ├── ai_analyzer.py          ← محرك الذكاء الاصطناعي للتشخيص
│   ├── scan_controller.py      ← منظم عملية الفحص
│   └── log_manager.py          ← حفظ السجلات
│
├── 📁 screens/                  ← شاشات التطبيق
│   ├── home.py                 ← لوحة التحكم + زر "ابدأ الفحص"
│   ├── insights.py             ← توصيات الذكاء الاصطناعي
│   ├── logs.py                 ← سجل الفحوصات السابقة
│   ├── about.py                ← بيانات المطور (م. ضياء صادق)
│   └── shell.py                ← شريط التنقل السفلي
│
├── 📁 widgets/                  ← عناصر واجهة مخصصة
│   ├── gauge.py                ← مؤشر السرعة/البينغ الدائري المتحرك
│   ├── glass_card.py           ← بطاقات بتأثير الزجاج
│   └── status_pill.py          ← شارة تقييم الشبكة
│
├── 📁 ui/
│   ├── theme.py                ← ألوان وثيمات Material Design 3
│   └── style.kv
│
├── 📁 assets/                   ← ضع الأيقونات والشعار هنا
│
└── 📁 data/
    └── troubleshooting.py      ← قاعدة المعرفة للحلول
```

---

## 🎯 المميزات الأساسية الموجودة فعلاً:

✅ زر "ابدأ الفحص" كبير وواضح
✅ 4 مقاييس حية متحركة (Latency, Speed, RSSI, Packet Loss)
✅ تشخيص ذكي بلغة إنجليزية بسيطة
✅ توصيات قابلة للتنفيذ (مع أيقونات)
✅ تبويبات: Home / AI Insights / Logs / About
✅ الوضع الداكن + ألوان كهربائية (أزرق/سماوي)
✅ تأثير الزجاج (Glassmorphism)
✅ بيانات المطور مذكورة بوضوح

---

## 💡 نصائح عملية:

1. **أول بناء يأخذ وقتاً طويلاً** ⏳ (20-40 دقيقة) لأنه يحمل Android SDK + يجمع كل المكتبات.
2. **أي تعديل بسيط على الكود + إعادة بناء** ← تستغرق دقيقة واحدة فقط (Buildozer يحفظ ذاكرة التخزين المؤقت).
3. **تأكد من إضافة الأيقونات** قبل البناء النهائي للنشر (وإلا سيستخدم شعار Kivy الافتراضي).
4. **اختبر على عدة أجهزة Android** حقيقي قبل النشر — المحاكي قد لا يكشف كل مشاكل الإشارة.

---

## ❓ مشاكل شائعة وحلولها:

| المشكلة | الحل |
|---------|------|
| `command not found: buildozer` | تأكد من تثبيتها عبر `pip install buildozer` |
| `SDK not found` | اضبط متغير `ANDROIDSDK` كما في الخطوة 2 |
| `Java not found` | ثبّت JDK 17 واضبط `JAVA_HOME` |
| `No space left on device` | تحتاج ~10 GB مساحة للبناء |
| التطبيق يفتح ويغلق فوراً | افحص `adb logcat` للخطأ، غالباً مشكلة صلاحيات |

---

> 📞 **المطور الرئيسي:**  
> **م. ضياء صادقعباس**  
> **مهندس اتصالات وشبكات**  
> **Telecommunications & Networks Engineer**

> إذا أردت مني إنشاء أيقونات جاهزة (PNG) أو إضافة ميزة جديدة (مثل رسم خريطة، أو تقرير PDF، أو مقارنة مزود خدمة)، فقط أخبرني.
