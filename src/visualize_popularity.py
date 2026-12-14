
import csv
import os
import matplotlib
matplotlib.use("Agg")  # headless: save files, never block
import matplotlib.pyplot as plt

# -----------------------------------
# 1. Load band popularity summary
# -----------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_PATH = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "band_popularity_summary.csv"
)

OUTPUT_DIR = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "charts"
)

os.makedirs(OUTPUT_DIR, exist_ok=True)

with open(INPUT_PATH, "r", encoding="utf-8-sig", newline="") as file:
    bands = list(csv.DictReader(file))

# Sort bands by total views
bands.sort(
    key=lambda x: int(x["total_views"]),
    reverse=True
)

band_names = [b["band_name"] for b in bands]

# -----------------------------------
# 2. Total views by band
# -----------------------------------

total_views = [
    int(b["total_views"]) for b in bands
]

plt.figure(figsize=(10, 6))

bars = plt.bar(band_names, total_views)

plt.title("Total YouTube Views by Band")
plt.xlabel("Band Name")
plt.ylabel("Total Views")
plt.xticks(rotation=20)

plt.ticklabel_format(
    style="plain",
    axis="y"
)

for bar in bars:
    value = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        value,
        f"{value:,.0f}",
        ha="center",
        va="bottom",
        fontsize=8
    )

plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_DIR, "total_views.png"),
    dpi=300
)

plt.close()

# -----------------------------------
# 3. Average views per video
# -----------------------------------

average_views = [
    float(b["average_views"]) for b in bands
]

plt.figure(figsize=(10, 6))

plt.bar(band_names, average_views)

plt.title("Average Views per Video by Band")
plt.xlabel("Band Name")
plt.ylabel("Average Views")
plt.xticks(rotation=20)

plt.ticklabel_format(
    style="plain",
    axis="y"
)

plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_DIR, "average_views.png"),
    dpi=300
)

plt.close()

# -----------------------------------
# 4. Total likes by band
# -----------------------------------

total_likes = [
    int(b["total_likes"]) for b in bands
]

plt.figure(figsize=(10, 6))

plt.bar(band_names, total_likes)

plt.title("Total YouTube Likes by Band")
plt.xlabel("Band Name")
plt.ylabel("Total Likes")
plt.xticks(rotation=20)

plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_DIR, "total_likes.png"),
    dpi=300
)

plt.close()

# -----------------------------------
# 5. Average engagement rate
# -----------------------------------

engagement_bands = [
    b for b in bands
    if b["average_engagement_rate"].strip()
]

engagement_names = [
    b["band_name"] for b in engagement_bands
]

engagement_rates = [
    float(b["average_engagement_rate"])
    for b in engagement_bands
]

plt.figure(figsize=(10, 6))

plt.bar(engagement_names, engagement_rates)

plt.title("Average Engagement Rate by Band")
plt.xlabel("Band Name")
plt.ylabel("Average Engagement Rate (%)")
plt.xticks(rotation=20)

plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_DIR, "engagement_rate.png"),
    dpi=300
)

plt.close()

print("\nALL VISUALIZATIONS COMPLETED!")
print("Charts saved in:", OUTPUT_DIR)
