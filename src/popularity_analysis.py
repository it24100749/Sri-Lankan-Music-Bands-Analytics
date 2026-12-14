
import csv
import os

# -----------------------------------
# 1. File paths
# -----------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_PATH = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "youtube_videos_cleaned.csv"
)

OUTPUT_DIR = os.path.join(BASE_DIR, "data", "processed")

# -----------------------------------
# 2. Read cleaned dataset
# -----------------------------------

with open(INPUT_PATH, "r", encoding="utf-8-sig", newline="") as file:
    videos = list(csv.DictReader(file))

print("Total videos loaded:", len(videos))

# -----------------------------------
# 3. Group videos by band
# -----------------------------------

band_data = {}

for video in videos:

    band = video["band_name"]

    if band not in band_data:
        band_data[band] = []

    band_data[band].append(video)

# -----------------------------------
# 4. Calculate popularity metrics
# -----------------------------------

band_summary = []

for band, records in band_data.items():

    total_videos = len(records)

    total_views = sum(
        int(v["view_count"]) for v in records
        if v["view_count"]
    )

    total_likes = sum(
        int(v["like_count"]) for v in records
        if v["like_count"]
    )

    total_comments = sum(
        int(v["comment_count"]) for v in records
        if v["comment_count"]
    )

    average_views = total_views / total_videos

    # Calculate average engagement using videos
    # where the engagement rate is available.
    valid_engagement_rates = [
        float(v["engagement_rate"])
        for v in records
        if v["engagement_rate"]
    ]

    if valid_engagement_rates:
        average_engagement = (
            sum(valid_engagement_rates) /
            len(valid_engagement_rates)
        )
    else:
        average_engagement = None

    band_summary.append({
        "band_name": band,
        "total_videos": total_videos,
        "total_views": total_views,
        "average_views": round(average_views, 2),
        "total_likes": total_likes,
        "total_comments": total_comments,
        "average_engagement_rate": (
            round(average_engagement, 2)
            if average_engagement is not None else ""
        )
    })

# -----------------------------------
# 5. Display total views ranking
# -----------------------------------

print("\n===== TOTAL VIEWS RANKING =====")

views_ranking = sorted(
    band_summary,
    key=lambda x: x["total_views"],
    reverse=True
)

for rank, band in enumerate(views_ranking, start=1):

    print(
        f"{rank}. {band['band_name']}: "
        f"{band['total_views']:,} views"
    )

# -----------------------------------
# 6. Display average views ranking
# -----------------------------------

print("\n===== AVERAGE VIEWS RANKING =====")

average_ranking = sorted(
    band_summary,
    key=lambda x: x["average_views"],
    reverse=True
)

for rank, band in enumerate(average_ranking, start=1):

    print(
        f"{rank}. {band['band_name']}: "
        f"{band['average_views']:,.2f} views/video"
    )

# -----------------------------------
# 7. Display engagement ranking
# -----------------------------------

print("\n===== AVERAGE ENGAGEMENT RANKING =====")

engagement_ranking = sorted(
    [
        b for b in band_summary
        if b["average_engagement_rate"] != ""
    ],
    key=lambda x: x["average_engagement_rate"],
    reverse=True
)

for rank, band in enumerate(engagement_ranking, start=1):

    print(
        f"{rank}. {band['band_name']}: "
        f"{band['average_engagement_rate']}%"
    )

# -----------------------------------
# 8. Display top 10 videos
# -----------------------------------

top_videos = sorted(
    videos,
    key=lambda x: int(x["view_count"])
    if x["view_count"] else 0,
    reverse=True
)[:10]

print("\n===== TOP 10 MOST VIEWED VIDEOS =====")

for rank, video in enumerate(top_videos, start=1):

    print(
        f"{rank}. {video['band_name']} | "
        f"{video['video_title']} | "
        f"{int(video['view_count'] or 0):,} views"
    )

# -----------------------------------
# 9. Save band summary
# -----------------------------------

os.makedirs(OUTPUT_DIR, exist_ok=True)

output_path = os.path.join(
    OUTPUT_DIR,
    "band_popularity_summary.csv"
)

fieldnames = [
    "band_name",
    "total_videos",
    "total_views",
    "average_views",
    "total_likes",
    "total_comments",
    "average_engagement_rate"
]

with open(output_path, "w", encoding="utf-8-sig", newline="") as file:

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(band_summary)

print("\n===== ANALYSIS COMPLETED =====")
print("Band summary saved:", output_path)
