# Your AI chat. Give him a body.

[![Latest release](https://img.shields.io/badge/latest_release-v1.0.22-blue)](https://github.com/nick3022226-stack/Visage/releases/latest)
[![Analyze APK](https://github.com/nick3022226-stack/Visage/actions/workflows/analyze-apk.yml/badge.svg?branch=main)](https://github.com/nick3022226-stack/Visage/actions/workflows/analyze-apk.yml)

![Visage logo](assets/visage-logo.png)

This repository contains an Android application package (APK) for the app with application ID `com.app.visagecompanion`.

## Family-friendly rules

![Visage warning screen: no inappropriate behavior and no swearing](assets/visage-warning.png)

**WARNING**

1. *No being inappropriate.*
2. *No swearing.*

## Website

Visit the [Visage website](https://8328-iuby6okpqh61p1kfjc66p-8ae84034.us5.manus.computer/).

## Download

Download [`visage.apk`](./visage.apk) from this repository. On an Android device, open the downloaded APK to install it. Android may ask you to allow installation from the app or browser used to download the file.

## APK details

| Property | Value |
|---|---|
| File | `visage.apk` |
| Version name | `1.0.22` |
| Version code | `10022` |
| Minimum Android SDK | `24` (Android 7.0) |
| Target Android SDK | `36` |
| File size | 69,083,227 bytes (about 65.9 MiB) |
| SHA-256 | `800e7eb1eafbd1dda979b6d046e13c6d70a634556a3660b6d7e386d34a339bfa` |

## Visage voice commands

### Lights

1. Turn on the light
2. Turn on the flashlight
3. Turn on the torch
4. Turn off the light
5. Turn off the flashlight
6. Turn off the torch

### Timer

7. Set a timer
8. Start a timer
9. Run a timer
10. Begin a timer
11. Pause the timer
12. Stop the timer
13. Hold the timer
14. Freeze the timer
15. Resume the timer
16. Continue the timer
17. Restart the timer
18. Cancel the timer
19. Clear the timer

### Music

20. Play music
21. Play a song
22. Dance to music
23. Listen to music
24. Start music
25. Play a beat

### Relaxation

26. Calm down
27. Relax
28. Settle down
29. Take a breath
30. Help me calm down

### Drawing

31. Draw
32. Drawing
33. Sketch
34. Paint

### Special occasions

35. Get ready for Halloween
36. Get ready for Thanksgiving
37. Get ready for Christmas
38. Get ready for Easter
39. Get ready for Valentine's Day
40. Happy birthday
41. Birthday mode

### Other recognized phrases

42. Good night
43. I'm sleepy
44. I'm angry
45. I'm frustrated
46. I'm sorry
47. Thank you
48. I'm confused
49. I'm excited
50. I'm sad
51. I'm scared
52. I did it!

## Unofficial PocketTTS setup

### How to set up PocketTTS generation parameters

1. Press **IMPORT REFERENCE VOICE (.WAV)** to import your reference voice.
2. Set **Temperature** to `0.3`.
3. Set **LSD steps** to `1`.
4. Set **CPU threads** to `4`.
5. Set **Pause after sentence** to `0 ms`.
6. Set **Maximum text tokens per segment** to `15`.

After setting all six parameters, press **SAVE SELECTION AND PARAMETERS** to save your settings.

## Automated analysis

The [Analyze APK workflow](.github/workflows/analyze-apk.yml) runs on pushes and pull requests. It checks the APK archive, reports its SHA-256 and Android manifest metadata, lists the DEX files, and uploads an analysis report as a workflow artifact.

The repository contains the APK binary, not the application source code. The workflow analyzes the APK; it does not rebuild the app.
It also runs `tests/test_pockettts_parameters.py` to verify that the documented PocketTTS settings and save instruction remain present and in order.
