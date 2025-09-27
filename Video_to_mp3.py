import os
import re
import subprocess

files = os.listdir("Video")
for file in files:
    # Tutorial number extract from "#.."
    tutorial_number = re.search(r'#(\d+)', file)
    tutorial_number = tutorial_number.group(1) if tutorial_number else "?"

    # Remove everything after "- Tutorial"
    clean_name = file.split("- Tutorial")[0].strip()

    # Remove unwanted "CodeWithHarry (...).mp4"
    clean_name = re.sub(r'CodeWithHarry\s*\(.*?\)\s*(\(\d+\))?\.mp4', '', clean_name).strip()

    # Remove starting "number -" part
    short_title = re.sub(r'^\d+\s*-\s*', '', clean_name).strip()

    print(f"{tutorial_number} {short_title}")
    subprocess.run(["ffmpeg", "-i", f"Video/{file}", f"audios/{tutorial_number}_{short_title}.mp3"])
