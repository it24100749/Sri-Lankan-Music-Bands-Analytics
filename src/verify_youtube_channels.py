"""Step 1: verify each channel ID and fetch channel-level statistics."""
import csv
import requests
from config import API_BASE, BANDS_CSV, CHANNELS_RAW, load_api_key

API_KEY = load_api_key()

with open(BANDS_CSV, "r", encoding="utf-8-sig", newline="") as f:
    bands = list(csv.DictReader(f))

results = []
print("\n===== YOUTUBE CHANNEL VERIFICATION =====")
for band in bands:
    name = band["band_name"]
    channel_id = (band.get("youtube_channel_id") or "").strip()
    if not channel_id:
        print(f"SKIPPED: {name} - no channel ID")
        continue
    try:
        r = requests.get(f"{API_BASE}/channels", timeout=30, params={
            "part": "snippet,statistics", "id": channel_id, "key": API_KEY})
        r.raise_for_status()
        items = r.json().get("items")
        if not items:
            print(f"NOT FOUND: {name}")
            continue
        ch = items[0]
        st = ch["statistics"]
        print(f"{name} -> {ch['snippet']['title']} | subs={st.get('subscriberCount', 'hidden')}")
        results.append({
            "band_name": name,
            "actual_channel_name": ch["snippet"]["title"],
            "channel_id": channel_id,
            "subscribers": st.get("subscriberCount", ""),
            "total_views": st.get("viewCount", ""),
            "video_count": st.get("videoCount", ""),
        })
    except requests.exceptions.RequestException as e:
        print(f"API ERROR for {name}: {e}")

if results:
    CHANNELS_RAW.parent.mkdir(parents=True, exist_ok=True)
    with open(CHANNELS_RAW, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=results[0].keys())
        w.writeheader()
        w.writerows(results)
    print("Saved:", CHANNELS_RAW)
else:
    print("No channel information collected.")
