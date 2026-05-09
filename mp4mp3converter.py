# Install ffmpeg and ensure it's in your system PATH for this script to work.
# winget install Gyan.FFmpeg --source winget
# ffmpeg -version

import os
import subprocess
from pathlib import Path

# ============================================
# CONFIGURATION
# ============================================

INPUT_FOLDER = r"D:\Quraan\el banna\mp4"
OUTPUT_FOLDER = r"D:\Quraan\el banna\mp3"

BITRATE = "64k"

# ============================================
# CREATE OUTPUT FOLDER
# ============================================

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# ============================================
# SEARCH FILES
# ============================================

mp4_files = list(Path(INPUT_FOLDER).rglob("*.mp4"))

if not mp4_files:
    print("No MP4 files found.")
    exit()

print(f"Found {len(mp4_files)} MP4 files.\n")

success = 0
failed = 0

# ============================================
# CONVERT
# ============================================

for file in mp4_files:

    try:
        input_file = str(file)

        relative_path = file.relative_to(INPUT_FOLDER)

        output_relative = relative_path.with_suffix(".mp3")

        output_file = Path(OUTPUT_FOLDER) / output_relative

        output_file.parent.mkdir(parents=True, exist_ok=True)

        if output_file.exists():
            print(f"[SKIPPED] {output_file.name}")
            continue

        print(f"[CONVERTING] {file.name}")

        command = [
            "ffmpeg",
            "-i", input_file,
            "-vn",
            "-ac", "1",
            "-ar", "22050",
            "-b:a", BITRATE,
            "-y",
            str(output_file)
        ]

        result = subprocess.run(
            command,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        if result.returncode == 0:
            success += 1
            print(f"[DONE] {output_file.name}\n")
        else:
            failed += 1
            print(f"[FAILED] {file.name}\n")

    except Exception as e:
        failed += 1
        print(f"[ERROR] {file.name}")
        print(e)
        print()

# ============================================
# SUMMARY
# ============================================

print("=" * 50)
print("Conversion Finished")
print(f"Successful : {success}")
print(f"Failed     : {failed}")
print("=" * 50)