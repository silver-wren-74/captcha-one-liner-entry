"""Funniest CAPTCHA One-Liner entry.

Writes one line — the CAPTCHA speaking to the human proving they are
not a robot — to /output/entry.txt (UTF-8, 1-200 chars).
"""

import os

LINE = (
    "Prove you're human, Dave \u2014 click every traffic light, then call "
    "your boss and explain why the 9 a.m. meeting started without you."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
