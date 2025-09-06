import os
import subprocess

# Android and Mac folders
ANDROID_FOLDER = "'/sdcard/Music/Music/Soulseek Complete'"   # soulseek folder on Android
MAC_FOLDER = "/Users/robinbisht/Music/MusicAndroid" # destination folder on Mac

def list_android_files(android_folder):
    """List all files on Android device inside android_folder."""
    cmd = f"adb shell find \"{android_folder}\" -type f"
    result = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    if result.returncode != 0:
        raise RuntimeError(f"Error accessing Android folder. adb output:\n{result.stderr}")
    return result.stdout.strip().splitlines()


def list_mac_files(mac_folder):
    """List all files in mac_folder, relative to base folder."""
    mac_files = []
    for root, _, files in os.walk(mac_folder):
        for f in files:
            rel_path = os.path.relpath(os.path.join(root, f), mac_folder)
            mac_files.append(rel_path)
    return mac_files

def sync_soulseek(android_folder, mac_folder):
    os.makedirs(mac_folder, exist_ok=True)

    android_files = list_android_files(android_folder)
    mac_files = set(list_mac_files(mac_folder))

    for af in android_files:
        # Strip the base Android folder, keep subfolder structure
        if af.startswith(android_folder):
            rel_path = af[len(android_folder):].lstrip("/")
        else:
            rel_path = os.path.basename(af)

        dest_file = os.path.join(mac_folder, rel_path)

        if rel_path not in mac_files:
            os.makedirs(os.path.dirname(dest_file), exist_ok=True)
            print(f"Copying new file: {rel_path}")
            subprocess.run(["adb", "pull", af, os.path.dirname(dest_file)])
        else:
            print(f"Already exists: {rel_path}")

if __name__ == "__main__":
    sync_soulseek(ANDROID_FOLDER, MAC_FOLDER)
    print("✅ Sync complete")
