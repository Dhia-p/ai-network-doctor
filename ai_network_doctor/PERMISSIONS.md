# AI Network Doctor — Android Permissions

These are the **exact** permissions the app requeststime and the **AndroidManifest.xml** entries they generate through Buildozer.

> You can verify them once the APK is built with:
> `aapt2 dump permissions bin/ai_network_doctor-1.0.0.apk`
> (or `aapt dump badging` / `apkanalyzer manifest print`)

---

## 1 · Network access

| Permission             | Why it is required                                                                |
| ---------------------- | ---------------------------------------------------------------------------------- |
| `android.permission.INTERNET` | Perform latency/speed probes, DNS lookups, HTTP downloads/uploads.           |
| `android.permission.ACCESS_NETWORK_STATE` | Detect whether you're on Wi-Fi, cellular, or offline so we can label the scan honestly. |

```xml
<uses-permission android:name="android.permission.INTERNET" />
<uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
```

## 2 · WiFi access

| Permission                   | Why it is required                                                    |
| ---------------------------- | ---------------------------------------------------------------------- |
| `android.permission.ACCESS_WIFI_STATE`  | Read `SSID`, current signal, link speed.                  |
| `android.permission.CHANGE_WIFI_STATE`  | Programmatically request a re-association when needed.  |

```xml
<uses-permission android:name="android.permission.ACCESS_WIFI_STATE" />
<uses-permission android:name="android.permission.CHANGE_WIFI_STATE" />
```

## 3 · Location (required to expose WiFi/cellular identifiers)

Starting with **Android 8 (API 26)** Google refuses to return the SSID unless the app holds *fine or coarse location*. Cellular RSRP/RSRQ is also tagged as a location-derived signal.

| Permission                                | Why it is required                                                            |
| ----------------------------------------- | ------------------------------------------------------------------------------ |
| `android.permission.ACCESS_FINE_LOCATION` | Required by `WifiManager.getScanResults()` and `LocationManager`.             |
| `android.permission.ACCESS_COARSE_LOCATION`| Required as fallback for older devices.                                       |
| `android.permission.ACCESS_CELL_LOCATION` | Required to read cellular CellInfo objects on some operators.                 |

```xml
<uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
<uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />
<uses-permission android:name="android.permission.ACCESS_CELL_LOCATION" />
```

> The app **does not collect or store GPS coordinates**. Location is requested solely to satisfy Google's gating of **SSID/cell identifiers** on API ≥ 26.

## 4 · Telephony (cellular metrics)

| Permission                       | Why it is required                                                  |
| -------------------------------- | -------------------------------------------------------------------- |
| `android.permission.READ_PHONE_STATE` | Read network operator, network type (LTE / NR / HSPA+), sim-state. |

```xml
<uses-permission android:name="android.permission.READ_PHONE_STATE" />
```

## 5 · Background work & UX

| Permission                              | Why it is required                                              |
| --------------------------------------- | ---------------------------------------------------------------- |
| `android.permission.WAKE_LOCK`          | Keep the screen awake for the brief duration of a network scan. |
| `android.permission.FOREGROUND_SERVICE` | Run a diagnostics service if the user backgrounds the scan.     |
| `android.permission.POST_NOTIFICATIONS` | Android 13+ requires opt-in to post scan-completion notifications. |

```xml
<uses-permission android:name="android.permission.WAKE_LOCK" />
<uses-permission android:name="android.permission.FOREGROUND_SERVICE" />
<uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
```

---

## Declaring permissions in the manifest

If you ever switch to a fully-native wrapper activity (e.g. wrap with a small Kotlin/Java layer instead of pure Kivy), drop this block into your `AndroidManifest.xml`:

```xml
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.dhiasadek.networkdoctor">

    <uses-sdk android:minSdkVersion="24" android:targetSdkVersion="33" />

    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
    <uses-permission android:name="android.permission.ACCESS_WIFI_STATE" />
    <uses-permission android:name="android.permission.CHANGE_WIFI_STATE" />
    <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
    <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />
    <uses-permission android:name="android.permission.READ_PHONE_STATE" />
    <uses-permission android:name="android.permission.ACCESS_CELL_LOCATION" />
    <uses-permission android:name="android.permission.WAKE_LOCK" />
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE" />
    <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />

    <application
        android:label="AI Network Doctor"
        android:icon="@mipmap/icon"
        android:allowBackup="true"
        android:theme="@style/AppTheme">
        <activity android:name="org.kivy.android.PythonActivity"
                  android:configChanges="mcc|mnc|locale|touchscreen|keyboard|keyboardHidden|navigation|orientation|screenLayout|fontScale|uiMode|smallestScreenSize|screenSize"
                  android:label="AI Network Doctor"
                  android:exported="true"
                  android:launchMode="singleTask">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
```

The same permission list is generated automatically because `buildozer.spec` carries them under `android.permissions = ...`.
