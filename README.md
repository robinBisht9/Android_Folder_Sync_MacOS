Absolutely 👍 Here’s a clean `README.md` you can put in your repo for the **Android → macOS Soulseek Sync** script:

---

````markdown
# Android Music Sync

A simple Python script to **sync music from an Android phone (Soulseek folder) to macOS**, preserving folder structure.  
It uses **ADB (Android Debug Bridge)** to detect and copy files.

---

## 📌 Features
- Copies all new files from `/sdcard/Soulseek Complete/` on Android to a chosen folder on macOS.
- Preserves **album/folder structure**.
- Skips files that already exist on Mac (no duplicates).
- Works with large music libraries.

---

## 🚀 Requirements

1. **Android device**
   - USB Debugging enabled (Settings → Developer Options → USB Debugging).
   - Connected via USB cable.

2. **Mac setup**
   - Install [Android Platform Tools](https://developer.android.com/tools/releases/platform-tools) (includes `adb`).
   - Python 3 installed.
   - Clone this repo.

---

## ⚙️ Setup

1. Verify ADB sees your phone:
   ```bash
   adb devices
````

Output should list your device as `device`.

2. Adjust the destination folder in `android_music_sync.py`:

   ```python
   ANDROID_FOLDER = "/sdcard/Soulseek Complete"
   MAC_FOLDER = "/Users/YOURNAME/Music/MusicAndroid"
   ```

3. Run the script:

   ```bash
   python3 android_music_sync.py
   ```

---

## 🗂️ Folder Structure

**Android:**

```
/sdcard/Soulseek Complete/
    Album1/
        song1.mp3
    Album2/
        track1.mp3
```

**Mac after sync:**

```
~/Music/MusicAndroid/
    Album1/
        song1.mp3
    Album2/
        track1.mp3
```

---

## 🔧 Troubleshooting

* **Error: device unauthorized**
  → Unlock your phone and accept the USB debugging popup.

* **Error: Permission denied (publickey)** when pushing to GitHub
  → Use HTTPS remote or set up SSH keys (see GitHub docs).

* **No files copied**
  → Check folder name and ensure `adb shell find "/sdcard/Soulseek Complete" -type f` lists files.

---

