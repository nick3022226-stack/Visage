# How to take care of Visage

Use this guide to install Visage safely, get the best experience from its documented commands, and keep the app and your device secure.

## 1. Install Visage from the official repository

Download [`visage.apk`](../visage.apk) from the Visage repository. The APK requires Android 7.0 (API 24) or newer. Before installing, check the version and SHA-256 value in the [repository README](../README.md#apk-details) if you want to verify the download.

Open the APK on your Android device and follow the installation prompts. If Android asks you to allow installs from your browser or file manager, grant that permission only to the app you are using and turn it off again when you are done.

## 2. Give clear, considerate requests

The repository documents voice phrases in categories such as lights, timers, music, relaxation, drawing, and special occasions. It lists examples like “Set a timer,” “Relax,” and “Draw.” These phrases are documentation examples; the repository does not verify that every phrase or action works at runtime on every device.

Try one short request at a time. Check the app or device to confirm the result before relying on it. For anything important—such as a timer, light, or reminder—use a backup method if the result matters.

## 3. Keep conversations family-friendly

Visage's documented rules are **no inappropriate behavior** and **no swearing**. Use kind, age-appropriate language. Avoid entering passwords, payment details, private addresses, or other sensitive information into an app unless you understand how that information is handled.

Do not rely on Visage for emergencies or professional medical, legal, or financial advice. Contact a trusted person or the appropriate service when you need real-world help.

## 4. Set up PocketTTS carefully

The repository includes an **unofficial** PocketTTS parameter guide. If you choose to follow it, use a reference voice that you own or have permission to use. The documented values are:

- Temperature: `0.3`
- LSD steps: `1`
- CPU threads: `4`
- Pause after sentence: `0 ms`
- Maximum text tokens per segment: `15`

The repository's PocketTTS test checks that these instructions are written in the README and appear in order. It does not run PocketTTS, verify the app's runtime settings, or test generated audio.

## 5. Keep the app and device in good order

Install APKs only from sources you trust. When checking for a newer Visage build, use the official repository and review the version details before installing it. Android's prompts differ by device, so read them before granting permissions.

If Visage does not behave as expected, close and reopen the app, check that the device is working normally, and try a documented phrase again. The repository contains the APK and supporting files, but not the Android source code or Gradle build files. It cannot be used to rebuild the app.

Before uninstalling or replacing an app, save anything you need. This repository does not document a Visage data backup or restore procedure.
