
import csv
import os
from datetime import datetime

# -----------------------------------
# 1. Define file paths
# -----------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

input_path = os.path.join(
    BASE_DIR, "data", "raw", "youtube_videos.csv"
)

output_path = os.path.join(
    BASE_DIR, "data", "processed", "youtube_videos_cleaned.csv"
)

# -----------------------------------
# 2. Read raw dataset
# -----------------------------------

with open(input_path, "r", encoding="utf-8-sig", newline="") as file:
    videos = list(csv.DictReader(file))

print("Original records:", len(videos))

# -----------------------------------
# 3. Clean and validate records
# -----------------------------------

cleaned_videos = []
seen_ids = set()
duplicate_count = 0

for video in videos:

    video_id = video["video_id"].strip()

    # Check duplicate video IDs
    if video_id in seen_ids:
        duplicate_count += 1
        continue

    seen_ids.add(video_id)

    # Clean text fields
    band_name = video["band_name"].strip()
    title = video["video_title"].strip()

    # Convert numeric fields
    numeric_fields = [
        "view_count",
        "like_count",
        "comment_count"
    ]

    for field in numeric_fields:

        value = video[field].strip()

        if value == "":
            video[field] = ""
        else:
            try:
                number = int(value)

                if number < 0:
                    video[field] = ""
                else:
                    video[field] = str(number)

            except ValueError:
                video[field] = ""

    # Validate published date
    try:
        published = datetime.fromisoformat(
            video["published_at"].replace("Z", "+00:00")
        )

        video["published_date"] = published.date().isoformat()

    except ValueError:
        video["published_date"] = ""

    # Calculate engagement rate only when all values exist
    views = video["view_count"]
    likes = video["like_count"]
    comments = video["comment_count"]

    if views and likes and comments and int(views) > 0:

        engagement_rate = (
            (int(likes) + int(comments)) / int(views)
        ) * 100

        video["engagement_rate"] = round(
            engagement_rate, 2
        )

    else:
        video["engagement_rate"] = ""

    cleaned_videos.append({
        "band_name": band_name,
        "video_id": video_id,
        "video_title": title,
        "published_at": video["published_at"],
        "published_date": video["published_date"],
        "view_count": video["view_count"],
        "like_count": video["like_count"],
        "comment_count": video["comment_count"],
        "engagement_rate": video["engagement_rate"],
        "video_url": video["video_url"],
        "collected_at": video["collected_at"]
    })

# -----------------------------------
# 4. Save cleaned dataset
# -----------------------------------

os.makedirs(os.path.dirname(output_path), exist_ok=True)

fieldnames = [
    "band_name",
    "video_id",
    "video_title",
    "published_at",
    "published_date",
    "view_count",
    "like_count",
    "comment_count",
    "engagement_rate",
    "video_url",
    "collected_at"
]

with open(output_path, "w", encoding="utf-8-sig", newline="") as file:

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(cleaned_videos)

# -----------------------------------
# 5. Display cleaning summary
# -----------------------------------

print("\n===== DATA CLEANING SUMMARY =====")

print("Original records:", len(videos))
print("Duplicate records removed:", duplicate_count)
print("Cleaned records:", len(cleaned_videos))

print("\nCleaned dataset saved:")
print(output_path)

print("\nDATA CLEANING COMPLETED!")
