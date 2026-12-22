import subprocess
import sys
from pathlib import Path

FILE = "chapter5_work_energy.py"
QUALITY = "h"   # l = 480p15 ، m = 720p30 ، h = 1080p60
SCENES = [
    "Intro", "ConstantForceWork", "Example5_1", "WorkIn3D", "VariableForce1D",
    "Example5_2_Spring", "Example5_3_Pendulum", "WorkEnergyTheorem",
    "Example5_4_Incline", "Summary",
]
RES = {"l": "480p15", "m": "720p30", "h": "1080p60"}[QUALITY]

# ۱. رندر هر صحنه به ترتیب
for s in SCENES:
    subprocess.run([sys.executable, "-m", "manim", f"-q{QUALITY}", FILE, s], check=True)

# ۲. ساختن لیست و چسباندن
folder = Path("media/videos") / Path(FILE).stem / RES
list_file = folder / "list.txt"
list_file.write_text("".join(f"file '{s}.mp4'\n" for s in SCENES), encoding="utf-8")

out = folder / "chapter5_full.mp4"
subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0",
                "-i", str(list_file), "-c", "copy", str(out)], check=True)
print("Done:", out)
