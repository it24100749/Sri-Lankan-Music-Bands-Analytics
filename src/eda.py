"""Step 3: quick inspection of the raw video dataset."""
import csv
from collections import Counter
from config import VIDEOS_RAW

with open(VIDEOS_RAW, "r", encoding="utf-8-sig", newline="") as f:
    videos = list(csv.DictReader(f))

print("\n===== DATASET OVERVIEW =====")
print("Records:", len(videos), "| Columns:", len(videos[0]) if videos else 0)
if videos:
    print("\n===== MISSING VALUES =====")
    for col in videos[0]:
        print(f"{col}: {sum(1 for v in videos if not (v[col] or '').strip())}")
    print("\n===== RECORDS PER BAND =====")
    for band, n in Counter(v['band_name'] for v in videos).items():
        print(f"{band}: {n}")
print("\nEDA COMPLETED")
