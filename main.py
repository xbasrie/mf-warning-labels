import os

TEXT = "WARNING: This AI may confidently explain things it just invented, then cite sources that do not exist, beautifully."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
