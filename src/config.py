"""Shared paths and helpers for the data pipeline."""
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
CHARTS_DIR = PROCESSED_DIR / "charts"

BANDS_CSV = RAW_DIR / "bands.csv"
VIDEOS_RAW = RAW_DIR / "youtube_videos.csv"
CHANNELS_RAW = RAW_DIR / "youtube_channel_verification.csv"
VIDEOS_CLEAN = PROCESSED_DIR / "youtube_videos_cleaned.csv"
BAND_SUMMARY = PROCESSED_DIR / "band_popularity_summary.csv"
CHANNEL_SUMMARY = PROCESSED_DIR / "youtube_analytics_summary.csv"

API_BASE = "https://www.googleapis.com/youtube/v3"


def load_api_key() -> str:
    """Read YOUTUBE_API_KEY from the environment or the project .env file."""
    key = os.getenv("YOUTUBE_API_KEY")
    if not key:
        env_file = BASE_DIR / ".env"
        if env_file.exists():
            for line in env_file.read_text(encoding="utf-8").splitlines():
                if line.strip().startswith("YOUTUBE_API_KEY="):
                    key = line.split("=", 1)[1].strip().strip('"').strip("'")
                    break
    if not key or key.startswith("your_"):
        raise SystemExit(
            "YouTube API key not found. Copy .env.example to .env and add your key."
        )
    return key
