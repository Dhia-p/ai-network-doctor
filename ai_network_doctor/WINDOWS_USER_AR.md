# 🪟 دليل مستخدمي Windows — AI Network Doctor
**المطور: م. ضياء صادقعباس**

---

## 🔴 المشكلة التي واجهتها:

```
pip : The term 'pip' is not recognized as the name of a cmdlet...
```

**السبب:** PowerShell لا يعرف مكان `pip`. يحدث لأن:
- ❌ Python غير مثبت
- ❌ Python مثبت لكن لم يُضَف إلى PATH أثناء التثبيت
- ❌ أنت تستخدم PowerShell قديم لم يُحدَّث بعد تثبيت Python

---

## ✅ الحل بإختصار شديد

### 1. تأكد من تثبيت Python بشكل صحيح:

افتح **PowerShell كمسؤول** (كليك يمين على Start → Terminal (Admin)):

```powershell
# اكتب هذا فقط لرؤية حالة Python:
python --version
```

---

### السيناريو أ: ظهر خطأ "Python not found"

→ **Python غير مثبت. ثبّته:**

1. اذهب إلى https://www.python.org/downloads/windows/
2. اضغط على **"Download Windows installer (64-bit)"**
3. شغّل الملف المحمَّل
4. **🚨 في أول شاشة، ضع علامة ✅ على:**
   ```
   ☑ Add python.exe to PATH
   ```
   هذه أهم خطوة في العملية كلها!
5. اضغط **"Install Now"**
6. انتظر حتى ينتهي التثبيت
7. **أغلق PowerShell وافتحه من جديد** (مهم جداً!)

الآن جرب:
```powershell
python --version      # يجب أن يظهر: Python 3.11.x
pip --version         # يجب أن يظهر رقم الإصدار
```

---

### السيناريو ب: ظهر رقم Python لكن `pip` لا يعمل

```powershell
# إصلاح pip الداخلي:
python -m ensurepip --upgrade

# بعدها جرب:
python -m pip --version
```

---

### السيناريو ج: كل شيء يعمل لكن تريد التأكد

استخدم دائماً الشكل الكامل لتجنب هذه المشكلة مستقبلاً:

```powershell
python -m pip install -r requirements.txt
```

بدلاً من:
```powershell
pip install -r requirements.txt   # ❌ قد لا تعمل
```

---

## 🎯 لتثبيت التطبيق فعلياً، اختر طريقتك:

### 💎 الخيار 1: نقل للهاتف واستخدام Pydroid 3 (الموصى به ⭐)

> بدون أي بناء على الكمبيوتر. هاتفك = بيئة التشغيل.

**الخطوات:**

1. **ضع المشروع على Google Drive** من الكمبيوتر:
   - افتح https://drive.google.com
   - ارفع مجلد `ai_network_doctor` كاملاً (أو zip)

2. **على هاتفك، افتح Google Drive:**
   - ثبّت Pydroid 3 من Play Store (مجاني)
   - داخل Pydroid: القائمة ☰ → Pip → Install → اكتب `kivymd` → Install
   - كرر ذلك مع `pillow` و `requests`
   - ابحث عن `main.py` داخل مجلد المشروع وافتحه
   - اضغط ▶️ Run

💡 **بديل أسهل:** أرسل مجلد المشروع لنفسك على WhatsApp من الكمبيوتر، افتحه على الهاتف، احفظه في `pydroid/projects/`، ثم افتحه من داخل Pydroid 3.

---

### 💎 الخيار 2: WSL على Windows (للمستخدم المتقدم)

> يبني APK حقيقي لكن يحتاج Linux داخل Windows.

```powershell
# في PowerShell كمسؤول:
wsl --install -d Ubuntu

# أعد تشغيل الكمبيوتر، ثم:
wsl

# داخل Ubuntu الآن:
sudo apt update && sudo apt upgrade -y
sudo apt install -y python3-pip openjdk-17-jdk unzip zip git

cd /mnt/c/Users/USER/Downloads/ai_network_doctor
pip install buildozer cython==0.29.36
buildozer -v android debug
```

⏳ **أول بناء: 30-60 دقيقة** لتحميل Android SDK.

ستجد الناتج في:
```
bin/ai_network_doctor-1.0.0-debug.apk
```

ثم انقله على الهاتف USB و ثبّته.

---

### 💎 الخيار 3: بناء APK في السحابة مجاناً

> أفضل خيار إذا حاسوبك بطيء أو ليس Linux.

**الخطوات:**

1. أنشئ حساب على GitHub.com
2. ارفع المشروع كـ repository
3. أضف ملف `.github/workflows/build.yml` (سأرسله لك جاهز)
4. اضغط Commit
5. اذهب لـ Actions → اختر آخر run → اضغط "buildozer-debug" → Download
6. خذ الـ APK وأرسله على هاتفك

---

## 🛠️ حل مشاكل Windows الشائعة:

### مشكلة: Python لا يزال لا يعمل بعد التثبيت

```powershell
# أضف Python إلى PATH يدوياً:
$env:Path += ";C:\Users\$env:USERNAME\AppData\Local\Programs\Python\Python311"
$env:Path += ";C:\Users\$env:USERNAME\AppData\Local\Programs\Python\Python311\Scripts"

# كل session يفتح PowerShell ستحتاج لإعادة هذا
# أو أضفه بشكل دائم:
[System.Environment]::SetEnvironmentVariable("Path", $env:Path + ";C:\Users\$env:USERNAME\AppData\Local\Programs\Python\Python311\Scripts", "User")
```

### مشكلة: "error: Microsoft Visual C++ 14.0 or greater is required"

هذه تعني خطأ في بناء C++ لـ Kivy. **الحل:**
- استخدم Pydroid 3 (الخيار 1) — يتجاوز هذه المشكلة
- أو ثبّت Visual Studio Build Tools من https://visualstudio.microsoft.com/visual-cpp-build-tools/

### مشكلة: PowerShell ما زال لا يرى pip

```powershell
# استخدم py launcher (يعمل على 99% من أنظمة Windows):
py -3 -m pip install -r requirements.txt
```

---

## ❓ أي الخيارات الأسهل لحالتك:

| حالتك | الخيار الأمثل |
|--------|--------------|
| هاتف Android متصل بالكمبيوتر | **Pydroid 3** ⭐ |
| حاسوبك يدعم WSL وصبور | **WSL** |
| تريد نشر على Play Store فعلاً | **WSL + توقيع** |
| لا تريد تعقيد | **GitHub Actions** (سحابة) |
| كل شيء معقد | **تطبيق مشابه على Google Play** |

---

> 🆘 **لو لا تزال تواجه مشاكل، أرسل لي صورة من رسالة الخطأ وأي نظام تشغيل عندك بالضبط، وسأساعدك مباشرة.**
