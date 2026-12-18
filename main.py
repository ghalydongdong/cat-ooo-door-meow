#!/usr/bin/env python3
"""u-geanvitor1-cat-s-out-of-office-aa7fccc5 entry: specific first beat, intent-reversal second beat, compressed."""
from pathlib import Path
PARTS=('My human is away until Monday; ', 'urgent matters may be meowed through the closed door at 3:12 AM.')
def emit():
    out=Path("/output/entry.txt")
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text("".join(PARTS),encoding="utf-8")
if __name__=="__main__":
    emit()
