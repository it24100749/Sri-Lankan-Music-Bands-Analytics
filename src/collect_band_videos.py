
import csv
import os
import requests
from datetime import datetime, timezone

# -----------------------------------
# 1. Load YouTube API key
# -----------------------------------

from config import BASE_DIR, load_api_key

API_KEY = load_api_key()

BASE_URL = "https://www.googleapis.com/youtube/v3"

# -----------------------------------
# 2. Read band information
# -----------------------------------

bands_path = os.path.join(BASE_DIR, "data", "raw", "bands.csv")

with open(bands_path, "r", encoding="utf-8-sig", newline="") as file:
    bands = list(csv.DictReader(file))


# -----------------------------------
# 3. Get uploads playlist ID
# -----------------------------------

def get_uploads_playlist(channel_id):

    url = f"{BASE_URL}/channels"

    params = {
        "part": "contentDetails",
        "id": channel_id,
        "key": API_KEY
    }

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    data = response.json()

    if not data.get("items"):
        print("Channel not found:", channel_id)
        return None

    return data["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]


# -----------------------------------
# 4. Get video IDs from playlist
# -----------------------------------

def get_playlist_videos(playlist_id):

    videos = []
    next_page_token = None

    while True:

        url = f"{BASE_URL}/playlistItems"

        params = {
            "part": "snippet,contentDetails",
            "playlistId": playlist_id,
            "maxResults": 50,
            "key": API_KEY
        }

        if next_page_token:
            params["pageToken"] = next_page_token

        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()

        data = response.json()

        for item in data.get("items", []):

            video_id = item["contentDetails"].get("videoId")

            if video_id:
                videos.append(video_id)

        next_page_token = data.get("nextPageToken")

        if not next_page_token:
            break

    return videos


# -----------------------------------
# 5. Get video statistics
# -----------------------------------

def get_video_statistics(video_ids):

    results = []

    # YouTube accepts up to 50 IDs per request
    for start in range(0, len(video_ids), 50):

        batch = video_ids[start:start + 50]

        url = f"{BASE_URL}/videos"

        params = {
            "part": "snippet,statistics",
            "id": ",".join(batch),
            "key": API_KEY
        }

        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()

        data = response.json()

        for video in data.get("items", []):

            snippet = video["snippet"]
            statistics = video.get("statistics", {})

            results.append({
                "video_id": video["id"],
                "video_title": snippet.get("title", ""),
                "published_at": snippet.get("publishedAt", ""),
                "view_count": statistics.get("viewCount", ""),
                "like_count": statistics.get("likeCount", ""),
                "comment_count": statistics.get("commentCount", ""),
                "video_url": f"https://www.youtube.com/watch?v={video['id']}"
            })

    return results


# -----------------------------------
# 6. Collect videos for all bands
# -----------------------------------

all_video_records = []

collected_at = datetime.now(timezone.utc).isoformat()

for band in bands:

    band_name = band["band_name"]
    channel_id = band["youtube_channel_id"]

    print("\nCollecting videos for:", band_name)

    try:

        playlist_id = get_uploads_playlist(channel_id)

        if not playlist_id:
            continue

        video_ids = get_playlist_videos(playlist_id)

        print("Videos found:", len(video_ids))

        video_data = get_video_statistics(video_ids)

        for video in video_data:

            all_video_records.append({
                "band_name": band_name,
                **video,
                "collected_at": collected_at
            })

        print("Videos collected:", len(video_data))

    except requests.exceptions.RequestException as error:
        print("API request failed for", band_name, ":", error)


# -----------------------------------
# 7. Save dataset
# -----------------------------------

output_path = os.path.join(
    BASE_DIR,
    "data",
    "raw",
    "youtube_videos.csv"
)

os.makedirs(os.path.dirname(output_path), exist_ok=True)

fieldnames = [
    "band_name",
    "video_id",
    "video_title",
    "published_at",
    "view_count",
    "like_count",
    "comment_count",
    "video_url",
    "collected_at"
]

with open(output_path, "w", encoding="utf-8-sig", newline="") as file:

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(all_video_records)


print("\n================================")
print("VIDEO COLLECTION COMPLETED")
print("Total videos collected:", len(all_video_records))
print("Output:", output_path)
print("================================")
