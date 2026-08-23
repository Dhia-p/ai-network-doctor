#!/usr/bin/env bash
# ============================================================
# wsl_install.sh — بيئة بناء APK على WSL من البداية للنهاية
# ============================================================
# شغّله مرة واحدة فقط. يأخذ 20-60 دقيقة لأول مرة.
# أعد التشغيل من الجهاز وسيفعل كل شيء: أدوات + تبعيات.
# ============================================================

set -e
echo "════════════════════════════════════════════════════════"
echo "  AI Network Doctor — WSL Build Environment Setup"
echo "════════════════════════════════════════════════════════"

if [[ "$EUID" -eq 0 ]]; then
  SUDO=""
else
  SUDO="sudo"
fi

echo ""
echo "[1/6] Updating package lists..."
$SUDO apt update -qq
$SUDO apt upgrade -y -qq

echo ""
echo "[2/6] Installing JDK 17, build tools, Python tooling..."
$SUDO apt install -y -qq \
  python3-pip python3-venv python3-dev \
  openjdk-17-jdk-headless \
  unzip zip git wget curl \
  libffi-dev libsdl2-dev libsdl2-image-dev \
  libsdl2-mixer-dev libsdl2-ttf-dev \
  libportmidi-dev libjpeg-dev libpng-dev \
  zlib1g-dev autoconf automake libtool \
  pkg-config gettext

echo ""
echo "[3/6] Setting Android SDK environment variables..."
# Create a folder for SDK
SDK_DIR="$HOME/android-sdk"
mkdir -p "$SDK_DIR/cmdline-tools"

if [ ! -d "$SDK_DIR/cmdline-tools/latest" ]; then
  echo "  Downloading Android command-line tools..."
  cd /tmp
  wget -q https://dl.google.com/android/repository/commandlinetools-linux-11076708_latest.zip -O cmdtools.zip
  unzip -q cmdtools.zip
  $SUDO mv cmdline-tools "$SDK_DIR/cmdline-tools/latest"
  rm cmdtools.zip
fi

# Persist environment vars in ~/.bashrc
cat >> ~/.bashrc <<EOF

# === Android SDK paths (AI Network Doctor) ===
export ANDROIDSDK="$SDK_DIR"
export ANDROID_HOME="$SDK_DIR"
export PATH="\$PATH:\$ANDROID_HOME/cmdline-tools/latest/bin:\$ANDROID_HOME/platform-tools:\$ANDROID_HOME/build-tools/34.0.0"
export JAVA_HOME="\$(readlink -f /usr/bin/javac | sed 's:bin/javac::')"
EOF
export ANDROIDSDK="$SDK_DIR"
export ANDROID_HOME="$SDK_DIR"
export PATH="$PATH:$ANDROID_HOME/cmdline-tools/latest/bin:$ANDROID_HOME/platform-tools:$ANDROID_HOME/build-tools/34.0.0"

echo ""
echo "[4/6] Installing Android platform & build-tools..."
yes | sdkmanager --licenses > /dev/null
sdkmanager "platform-tools" "platforms;android-33" "build-tools;33.0.2" 2>&1 | tail -3

echo ""
echo "[5/6] Installing Python build tools..."
pip install --upgrade pip --quiet
pip install --quiet cython==0.29.36 buildozer

echo ""
echo "[6/6] Verifying installation..."
buildozer --version 2>&1 | head -1
java -version 2>&1 | head -1
echo "  Android SDK at: $ANDROIDSDK"
echo "  Disk free:    $(df -h $HOME | tail -1 | awk '{print $4}')"

echo ""
echo "════════════════════════════════════════════════════════"
echo "  ✅ Setup complete!"
echo "  → Now cd to the project and run: buildozer -v android debug"
echo "════════════════════════════════════════════════════════"
