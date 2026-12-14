"""Utility: test that the YouTube API key works."""
import requests
from config import API_BASE, load_api_key

r = requests.get(f"{API_BASE}/channels", timeout=30, params={
    "part": "snippet,statistics", "id": "UC_x5XG1OV2P6uZZ5FSM9Ttw", "key": load_api_key()})
print("HTTP status:", r.status_code)
if r.ok and r.json().get("items"):
    ch = r.json()["items"][0]
    print("API CONNECTION SUCCESSFUL:", ch["snippet"]["title"])
else:
    print("API ERROR:", r.text)
