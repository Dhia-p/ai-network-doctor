# 🪟 بناء APK على Windows — دليل كامل بالعربية
**AI Network Doctor — الإعداد والبناء خطوة بخطوة**

> **الطريقة الوحيدة الموثوقة:**  
> Windows → **WSL (Ubuntu)** → **Buildozer** → **APK** → **الهاتف**

⏳ **الوقت الإجمالي:** 60-90 دقيقة (معظمها انتظار البناء الأول)

---

## 📋 ما ستحتاج:

| المطلب | التفاصيل |
|--------|---------|
| Windows 10/11 | أي إصدار حديث |
| 10 GB مساحة فارغة | على الأقل لوصول SDK والمكتبات |
| 5 GB RAM | الـ WSL يحتاج ذاكرة |
| اتصال إنترنت | لتنزيل 1 GB من SDK والملفات |
| 90 دقيقة صبر | أول مرة فقط |

---

## 🛠️ المرحلة 1: تفعيل WSL وتثبيت Ubuntu (5 دقائق)

### الخطوة 1: افتح PowerShell كمسؤول

- اضغط كليك يمين على **Start** (أيقونة Windows)
- اختر: **Terminal (Admin)** أو **PowerShell (Admin)**
- ✅ يجب أن يكون Administrator

### الخطوة 2: ثبّت WSL

```powershell
wsl --install -d Ubuntu-22.04
```

ستظهر رسالة "The requested operation is successful". **أعد تشغيل الكمبيوتر الآن.**

### الخطوة 3: بعد إعادة التشغيل

- افتح **Ubuntu** من قائمة Start
- انتظر حتى يكمل الإعداد
- سيطلب منك **اسم مستخدم وكلمة مرور UNIX** — اختر ما تريد (لا علاقة له بـ Windows)

### الخطوة 4: حدّث الحزم

```bash
sudo apt update
sudo apt upgrade -y
```

---

## 🛠️ المرحلة 2: نقل ملفات المشروع إلى WSL (5 دقائق)

### من PowerShell:

```powershell
# افتح Terminal عادي واكتب:
explorer "$env:USERPROFILE\Downloads"
```

سترى مجلد `ai_network_doctor` الذي استخرجته.

### انقله إلى WSL:

```powershell
wsl --shutdown
wsl
```

### داخل Ubuntu الآن:

```bash
# أنشئ مجلد للمشروع وانسخ الملفات
mkdir -p ~/ai_network_builder
cp -r /mnt/c/Users/USER/Downloads/ai_network_doctor/* ~/ai_network_builder/
cd ~/ai_network_builder
ls
```

يجب أن ترى: `main.py`, `app.py`, `buildozer.spec`, إلخ.

> 💡 **`/mnt/c/`** هو قرص C في Windows داخل WSL. استخدمه للوصول لملفاتك.

---

## 🛠️ المرحلة 3: إعداد بيئة البناء بنقرة واحدة (30-60 دقيقة)

### الطريقة السهلة: شغّل السكربت التلقائي

داخل Ubuntu:

```bash
# أنشئ ملف السكربت (أو انسخه من المشروع)
cat > ~/setup_wsl.sh <<'BASH_EOF'
#!/bin/bash
set -e
echo "Setting up build environment..."

sudo apt update -qq
sudo apt upgrade -y -qq
sudo apt install -y -qq python3-pip python3-venv \
     openjdk-17-jdk-headless \
     unzip zip git wget curl \
     libffi-dev libsdl2-dev libsdl2-image-dev \
     libportmidi-dev libjpeg-dev libpng-dev \
     zlib1g-dev autoconf libtool pkg-config

# Android SDK
export ANDROIDSDK="$HOME/android-sdk"
mkdir -p "$ANDROIDSDK/cmdline-tools"
cd /tmp
wget -q https://dl.google.com/android/repository/commandlinetools-linux-11076708_latest.zip -O cmdtools.zip
unzip -q cmdtools.zip
sudo mv cmdline-tools "$ANDROIDSDK/cmdline-tools/latest"

cat >> ~/.bashrc <<'EOF'
export ANDROIDSDK="$HOME/android-sdk"
export ANDROID_HOME="$HOME/android-sdk"
export PATH="$PATH:$ANDROID_HOME/cmdline-tools/latest/bin:$ANDROID_HOME/platform-tools"
export JAVA_HOME="$(readlink -f /usr/bin/javac | sed 's:bin/javac::')"
EOF

export ANDROIDSDK="$HOME/android-sdk"
export PATH="$PATH:$ANDROIDSDK/cmdline-tools/latest/bin:$ANDROIDSDK/platform-tools"

yes | sdkmanager --licenses > /dev/null
sdkmanager "platform-tools" "platforms;android-33" "build-tools;33.0.2"

pip install --quiet cython==0.29.36 buildozer

echo "✅ Setup done!"
BASH_EOF

chmod +x ~/setup_wsl.sh
~/setup_wsl.sh
```

أو **شغّل السكربت المنسوخ من المشروع مباشرة:**

```bash
# إذا نقلت سكربتي setup_wsl.sh مع المشروع:
cd ~/ai_network_builder
bash wsl_install.sh
```

### ⚠️ المشكلة المتكررة: السكربت يحتاج إذنك

إذا توقف عند "yes/no" أو "permission denied"، افعلها يدوياً:

```bash
sudo sed -i 's/yes |/echo y |/g' ~/setup_wsl.sh
sudo chmod +x ~/setup_wsl.sh
```

### التحقق:

```bash
buildozer --version
java -version
echo $ANDROIDSDK
```

يجب أن ترى 3 أسطر بدون خطأ.

---

## 🛠️ المرحلة 4: ابدأ بناء APK (30-60 دقيقة!)

```bash
cd ~/ai_network_builder
bash build_apk.sh
```

### ماذا يحدث:

| المرحلة | الوقت | الوصف |
|---------|-------|------|
| 📦 تنزيل Android SDK | 5-10 دقائق | تنزيل ~700 MB |
| 📚 تنزيل Python libraries | 5-10 دقائق | Kivy, KivyMD, ... |
| 🔨 Compile Cython | 10-15 دقيقة | تجميع كل التبعيات لـ ARM |
| 📱 تجميع APK | 5-10 دقائق | بناء ملف Android |
| ✅ Sign APK | 1 دقيقة | التوقيع بملف debug |

> **أول بناء = أبطأ بكثير.** البناء الثاني والثالث = **دقيقة واحدة فقط** لأن الذاكرة مخزّنة.

---

## ✅ المرحلة 5: APK جاهز! (5 دقائق)

بعد نجاح البناء:

```bash
ls -lh bin/
# ستجد:
# ai_network_doctor-1.0.0-debug.apk
```

---

## 📱 المرحلة 6: نقل APK للهاتف (5 دقائق)

### الطريقة 1: كابل USB (الأسهل)

```bash
# وصّل هاتفك، فعّل USB Debugging
# ثم ثبّت APK مباشرة:
adb install bin/ai_network_doctor-1.0.0-debug.apk
```

أو:
```bash
# انسخه لـ Windows أولاً ثم في Android على الهاتف:
cp bin/ai_network_doctor-1.0.0-debug.apk /mnt/c/Users/USER/Desktop/
```

ثم وصّل الهاتف كـ USB File Transfer → انسخه → افتحه واضغط "تثبيت".

### الطريقة 2: Google Drive / WhatsApp
```powershell
# في Windows PowerShell:
explorer "C:\Users\USER\Desktop\ai_network_doctor-1.0.0-debug.apk"
```
ثم ارفعه على Drive أو أرسله لنفسك على WhatsApp، افتحه على الهاتف، اضغط "تثبيت".

---

## ⚠️ أذونات الهاتف الأولية

بعد فتح التطبيق لأول مرة، سيطلب أذونات:

```
✅ Allow Network connectivity          (للاتصال)
✅ Allow Location/Fine Location       (مطلوب لاسم WiFi - Android 8+)
✅ Allow Notifications               (لو ظهر)
✅ Allow Storage                     (لحفظ السجلات)
```

**امنح كل شيء** — وإلا ستفشل الفحوصات.

---

## 🆘 المشاكل الشائعة وحلولها:

### ❌ "wsl --install" → "0x80370102"

أي أن virtualization معطلة:

1. أعد تشغيل الكمبيوتر
2. ادخل BIOS (عادة F2 أو Del عند بداية التشغيل)
3. ابحث عن: **Virtualization / AMD-V / Intel VT-x**
4. فعّلها
5. Save & Exit
6. أعد التشغيل
7. جرب `wsl --install` مرة أخرى

---

### ❌ السكربت توقف ولم يكتمل

شغّل الأوامر يدوياً سطراً بسطر لإيجاد المشكلة:

```bash
sudo apt update
sudo apt upgrade -y
sudo apt install -y python3-pip openjdk-17-jdk wget unzip
# ... استمر مرحلياً
```

---

### ❌ "Permission denied" أثناء البناء

```bash
cd ~/ai_network_builder
sudo chown -R $USER:$USER .
bash build_apk.sh
```

---

### ❌ "Java not found" مع Buildozer

```bash
export JAVA_HOME=$(readlink -f /usr/bin/javac | sed 's:bin/javac::')
echo $JAVA_HOME
```

إذا لم تُعِيد مسار، ثبّتها يدوياً:
```bash
sudo apt install -y openjdk-17-jdk-headless
```

---

### ❌ البناء فشل بعد 30 دقيقة بـ "out of memory"

أعد تشغيل WSL بذاكرة أكبر — أنشئ ملف `%USERPROFILE%\.wslconfig` في Windows:

```ini
[wsl2]
memory=8GB
swap=4GB
```

احفظه، ثم في PowerShell:
```powershell
wsl --shutdown
wsl
```

---

### ❌ APK يفتح ويغلق فوراً على الهاتف

1. وصّل الهاتف بالكمبيوتر
2. في PowerShell:
   ```powershell
   adb logcat | findstr PythonActivity
   ```
3. اقرأ آخر سطر — فيه رسالة الخطأ
4. شائع: **"Permission Denied"** ← امنح كل الأذونات في الهاتف

---

## 🎉 ملخص فائق الاختصار:

```powershell
# PowerShell كمسؤول:
wsl --install -d Ubuntu-22.04
# أعد التشغيل

wsl
# داخل Ubuntu:
cd /mnt/c/Users/USER/Downloads/ai_network_doctor
bash wsl_install.sh         # إذا وفّرته مع المشروع
bash build_apk.sh           # أو: buildozer -v android debug
# انتظر 30-60 دقيقة...

# ثم في Windows PowerShell:
explorer .\Desktop\ai_network_doctor-1.0.0-debug.apk
# انقله على الهاتف بالواتساب أو USB
```

---

## 💡 إذا واجهت أي مشكلة، أرسل لي:

1. **صورة الخطأ** من Terminal
2. **نظام التشغيل:** Windows 11 Home/Pro? إصدار Ubuntu: 22.04 أو غيره?
3. **متى حدث:** أثناء تثبيت WSL / أثناء التحميل / أثناء البناء?

وسأعطيك حلاً فوراً.

> 🎯 **المطور الرئيسي: م. ضياء صادقعباس**  
> **Telecommunications & Networks Engineer**
