# Google Play Store — Launch Checklist

This guide walks through packaging **AI Network Doctor** as a signed `.aab` and uploading it to the Play Console under Eng. Dhia Sadek Abbas's account.

---

## 1 · Pre-flight

| Item                                                                                          | Status |
| ---------------------------------------------------------------------------------------------- | ------ |
| Unique package name (e.g. `com.dhiasadek.networkdoctor`)                                       | ✅     |
| App icon 512 × 512 PNG (and adaptive icon layers)                                              | ⬜     |
| Feature graphic 1024 × 500 PNG                                                                | ⬜     |
| Phone screenshots (min 2 — we recommend 6)                                                     | ⬜     |
| Short description (≤ 80 chars)                                                                 | ⬜     |
| Long description (≤ 4000 chars)                                                                 | ⬜     |
| Privacy policy URL (hosted publicly)                                                            | ⬜     |
| App category: Tools                                                                            | ⬜     |
| Content rating form completed (IARC questionnaire)                                              | ⬜     |

## 2 · Sign the APK / AAB

```bash
# Generate the keystore (one-time, keep safe — losing it = can't update your app)
keytool -genkeypair -v \
        -keystore release.jks \
        -alias ainw \
        -keyalg RSA -keysize 2048 \
        -validity 10000
```

Add this to `buildozer.spec` (or pass an env var):

```ini
android.release_keystore = %(HOME)s/.keystores/release.jks
android.release_keystore_alias = ainw
android.release_keystore_password = <your_password>
```

## 3 · Build the signed `.aab` (Play Store bundle)

```bash
buildozer android clean
buildozer android release
buildozer android aab
ls -lh bin/ai_network_doctor-1.0.0.aab
```

## 4 · Local validation

```bash
# Install bundletool
# https://developer.android.com/studio command-line tools
bundletool build-apks \
   --bundle=bin/ai_network_doctor-1.0.0.aab \
   --output=ai_network_doctor.apks \
   --connected-device

bundletool install-device --apks=ai_network_doctor.apks
```

## 5 · Play Console upload

1. Open the [Play Console](https://play.google.com/console).
2. **Create app** → name "AI Network Doctor" → language English.
3. **Dashboard → Create new release** (Internal / Closed testing first is recommended).
4. Upload `bin/ai_network_doctor-1.0.0.aab`.
5. Fill in "Release notes".
6. Complete **App content** page:
   - Privacy policy URL
   - App access (none required)
   - Ads (no)
   - Content rating
   - Target API form
   - Data safety — this app collects **no user data**, all logs are on-device.
7. **Pricing & distribution** → free, available in your target countries.
8. **Review and roll out** → Internal testing track first, then Production.

## 6 · Permissions / Data Safety form

You will be asked to declare each permission's purpose:

| Permission                  | Disclosure                                                    |
| --------------------------- | -------------------------------------------------------------- |
| Wi-Fi / Network info        | Used to collect diagnostic data with user's consent            |
| Location                    | Used only to read SSID/cell identifiers (Android-8+ requirement) |
| No data collected by Google | This app **does not transmit** any data off-device             |

## 7 · Versioning & updates

Plan a `android.api` bump (33 → 34) for the next release. Buildozer reads the version directly from `app = { version = ... }` in `main.py`. Bump it and rebuild — Play Console increments automatically.

## 8 · Acceptance criteria (Play review)

Before submitting, manually verify on **three** real devices:

- [ ] Cold start → Start Scan → gauges animate → verdict pill renders.
- [ ] Switch to **Logs** → entry is there with metrics.
- [ ] Open **AI Insights** → explanation + recommendations appear.
- [ ] Open **About** → "Eng. Dhia Sadek Abbas" & "Telecommunications & Networks Engineer" are visible.
- [ ] Background/Foreground — no crash.
- [ ] Run repeatedly — no stale progress bar (load latest .aab APK once available).

## 9 · Post-launch monitoring (Google recommended)

- Watch **Android Vitals** for ANR / crash rate.
- Respond to user reviews flagged as low rating.
- Roll out updates with staged rollout (10 % → 25 % → 50 % → 100 %).

---

©  Eng. Dhia Sadek Abbas — AI Network Doctor v1.0.0
