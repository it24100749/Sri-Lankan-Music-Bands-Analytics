"""Step 5: channel-level ranking (subscribers, views, average views per video)."""
import csv
from config import CHANNELS_RAW, CHANNEL_SUMMARY

with open(CHANNELS_RAW, "r", encoding="utf-8-sig") as f:
    bands = list(csv.DictReader(f))

for b in bands:
    b["subscribers"] = int(b["subscribers"] or 0)
    b["total_views"] = int(b["total_views"] or 0)
    b["video_count"] = int(b["video_count"] or 0)
    b["average_views"] = b["total_views"] / b["video_count"] if b["video_count"] else 0


def show(title, key, fmt="{:,.0f}"):
    print(f"\n===== {title} =====")
    for i, b in enumerate(sorted(bands, key=lambda x: x[key], reverse=True), 1):
        print(f"{i}. {b['band_name']}: {fmt.format(b[key])}")


show("SUBSCRIBER RANKING", "subscribers")
show("TOTAL VIEWS RANKING", "total_views")
show("AVERAGE VIEWS PER VIDEO", "average_views")
print(f"\nChannels: {len(bands)} | Subscribers: {sum(b['subscribers'] for b in bands):,} "
      f"| Views: {sum(b['total_views'] for b in bands):,}")

CHANNEL_SUMMARY.parent.mkdir(parents=True, exist_ok=True)
with open(CHANNEL_SUMMARY, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["band_name", "subscribers", "total_views",
                                      "video_count", "average_views"])
    w.writeheader()
    for b in bands:
        w.writerow({k: (round(b[k], 2) if k == "average_views" else b[k]) for k in w.fieldnames})
print("Saved:", CHANNEL_SUMMARY)
