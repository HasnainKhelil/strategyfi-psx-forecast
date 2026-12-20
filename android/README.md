# Android source and builds

This Android project contains the PSX app flavor. Inference is designed to run on the device using ONNX Runtime. Internet access is needed for PSX and SCS Trade market data. APKs, model exports, SDK installation, and release signing material are not included.

## Prerequisites

- Python 3.11 and the repository's `requirements.txt`
- JDK 17, Android SDK platform 35, and Android build tools
- Local Hugging Face cache containing `NeoQuasar/Kronos-small` and `NeoQuasar/Kronos-Tokenizer-base`
- The optional export packages in `android/requirements-export.txt`

The helper `setup_tools.py` installs a local build toolchain under `android/tools`. Review it before running and follow any SDK licence prompts yourself.

## Build

From the repository root, create and activate a Python environment, install `requirements.txt` and `android/requirements-export.txt`, then make one desktop forecast to cache the model and tokenizer. Run:

```powershell
python android/export_models.py
python android/prepare.py
python android/setup_tools.py
.\android\build.ps1 -Tasks @('assemblePsxDebug')
```

The export script writes ONNX files under ignored `android/models/`. `prepare.py` copies them into ignored Android assets. The debug APK is written under `android/app/build/outputs/apk/psx/debug/`.

## Release signing

Release signing keys and passwords are private build material. Never commit `android/signing/`, `release.properties`, `.jks`, or `.keystore` files. Keep any release key securely backed up.

## Runtime notes

The Android app serves its local UI on loopback with a random per-launch session token and Origin checks. It needs network access for live market data and does not place trades. Forecasts are uncertain estimates and are not financial advice.

For a signed build, supply FORECAST_KEY_PASSWORD through a secret manager. Set FORECAST_KEYSTORE to the absolute path of the private JKS file if stored outside android/signing. Use the release task for your flavor. Keep the original signing identity for updates.
