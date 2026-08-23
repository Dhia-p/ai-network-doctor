# ============================================================
# buildozer.spec — AI Network Doctor (Android build recipe)
# Cleaned & verified for first-build success on WSL/Ubuntu.
# Maintainer: Eng. Dhia Sadek Abbas
# ============================================================

[app]
# ----- App identity -----
title             = AI Network Doctor
package.name      = ai_network_doctor
package.domain    = com.dhiasadek.networkdoctor
source.dir        = .
source.include_exts = py,png,jpg,kv,atlas,json,ttf
version           = 1.0.0

# ----- Dependencies (p4a bundles python3; kivymd is pip-installed) -----
requirements = python3, kivy==2.3.0, kivymd==1.1.1, pillow, requests, pyjnius, android

# ----- Screen -----
orientation = portrait

# ----- Arch (arm64 = modern devices; armeabi-v7a = older 32-bit) -----
android.archs = arm64-v8a, armeabi-v7a

# ----- SDK/API levels -----
android.minapi      = 24          # Android 7.0+
android.api         = 33          # Android 13
android.targetsdk   = 33
android.accept_sdk_license = True

# ----- Permissions (all declared at runtime on the phone) -----
android.permissions = INTERNET, ACCESS_NETWORK_STATE, ACCESS_WIFI_STATE, \
                      CHANGE_WIFI_STATE, ACCESS_FINE_LOCATION, \
                      ACCESS_COARSE_LOCATION, READ_PHONE_STATE, \
                      ACCESS_CELL_LOCATION, WAKE_LOCK, \
                      FOREGROUND_SERVICE, POST_NOTIFICATIONS

# ----- AndroidX (REQUIRED by KivyMD 1.1.1 MD3 components) -----
android.enable_androidx = True

# ----- App icons & splash (files generated in assets/) -----
icon.filename        = %(source.dir)s/assets/icon.png
presplash.filename   = %(source.dir)s/assets/presplash.png

# ----- Logging verbosity (1 for debugging, 0 in production) -----
# p4a.log_level = 1

# ----- Use development branch of python-for-android -----
p4a.branch = develop

# ------------------------------------------------------------
# RELEASE SIGNING (fill in before `buildozer android release`)
# ------------------------------------------------------------
# android.release_keystore = %(source.dir)s/release.jks
# android.release_keystore_alias = ainw
# android.release_keystore_password = <your-password>
# android.release_keystore_privatekey_password = <your-password>
# ------------------------------------------------------------
# Build commands:
#   debug : buildozer -v android debug
#   AAB   : buildozer android release && buildozer android aab
# ============================================================
