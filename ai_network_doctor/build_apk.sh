#!/usr/bin/env bash
# ============================================================
# build_apk.sh — بناء APK للتطبيق بنقرة واحدة
# ============================================================
# يدخل المشروع، يبني APK بصيغة debug ثم يخبرك بمكانه.
# ============================================================

set -e
PROJECT_DIR="$HOME/ai_network_builder"
APK_DIR="$(pwd)"
APK_NAME="ai_network_doctor-1.0.0-debug.apk"

cd "$APK_DIR"

echo "════════════════════════════════════════════════════════"
echo "  Building APK from $(pwd)"
echo "════════════════════════════════════════════════════════"

if [ ! -f "main.py" ]; then
  echo "❌ main.py not found! cd إلى مجلد المشروع ثم أعد المحاولة."
  exit 1
fi

# تنظيف مساحة disk إذا احتجنا
df -h ~/  | tail -1

# ابدأ البناء — أول مرة يأخذ 20-60 دقيقة
echo "[BUILD STARTED — هذا قد يستغرق من 20 إلى 60 دقيقة]"
echo ""
time buildozer -v android debug 2>&1 | tee build.log

echo ""
echo "════════════════════════════════════════════════════════"
if [ -f "bin/$APK_NAME" ]; then
  echo "  ✅ BUILD SUCCESSFUL!"
  echo ""
  echo "  Location : $(pwd)/bin/$APK_NAME"
  echo "  Size     : $(ls -lh bin/$APK_NAME | awk '{print $5}')"
  echo ""
  echo "  To install on phone via USB:"
  echo "    adb install bin/$APK_NAME"
  echo ""
  echo "  To copy to Windows:"
  echo "    cp bin/$APK_NAME /mnt/c/Users/\$USER/Desktop/"
else
  echo "  ❌ BUILD FAILED — انظر build.log"
fi
echo "════════════════════════════════════════════════════════"
