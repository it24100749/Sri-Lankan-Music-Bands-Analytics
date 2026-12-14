
import csv
from pathlib import Path

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

DASHBOARD_DIR = Path(__file__).resolve().parent
PROJECT_DIR = DASHBOARD_DIR.parent

PROFILE_PATH = DASHBOARD_DIR / "data" / "band_profiles.csv"
SUMMARY_PATH = PROJECT_DIR / "data" / "processed" / "band_popularity_summary.csv"
VIDEOS_PATH = PROJECT_DIR / "data" / "processed" / "youtube_videos_cleaned.csv"
CHANNELS_PATH = PROJECT_DIR / "data" / "processed" / "youtube_analytics_summary.csv"

IMAGE_DIR = DASHBOARD_DIR / "assets" / "bands"


# --------------------------------------------------
# BAND IMAGE MAPPING
# --------------------------------------------------

_IMAGE_KEYS = {
    "Marians": "marians",
    "Gypsies": "gypsies",
    "Flashback": "flashback",
    "NEWS (Sarith & Surith)": "news",
    "Avatar Band SL": "avatar",
    "Infinity": "infinity",
    "Centigradz": "centigradz",
    "Yaka Crew": "yaka_crew",
    "WAYO": "wayo",
    "Line One": "line_one",
}


class _ImageLookup(dict):
    """Find band images without case-sensitive filename issues."""

    def get(self, name, default=None):
        key = _IMAGE_KEYS.get(name)

        if key and IMAGE_DIR.exists():
            for file in IMAGE_DIR.iterdir():
                if file.stem.lower() == key.lower():
                    return file.name

        return default


BAND_IMAGES = _ImageLookup()


# --------------------------------------------------
# BAND COLOURS
# --------------------------------------------------

BAND_COLORS = {
    "Marians": "#A78BFA",
    "Gypsies": "#22D3EE",
    "Flashback": "#F59E0B",
    "NEWS (Sarith & Surith)": "#F472B6",
    "Avatar Band SL": "#34D399",
    "Infinity": "#818CF8",
    "Centigradz": "#FB7185",
    "Yaka Crew": "#FBBF24",
    "WAYO": "#2DD4BF",
    "Line One": "#C084FC",
}


# --------------------------------------------------
# CSV LOADER
# --------------------------------------------------

def load_csv(path):
    if not path.exists():
        raise FileNotFoundError(
            f"Required data file not found: {path}"
        )

    with open(path, "r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


# --------------------------------------------------
# SAFE CONVERSIONS
# --------------------------------------------------

def safe_int(value):
    try:
        return int(
            float(str(value).replace(",", "").strip())
        )
    except (TypeError, ValueError):
        return 0


def safe_float(value):
    try:
        return float(
            str(value).replace(",", "").strip()
        )
    except (TypeError, ValueError):
        return 0.0


# --------------------------------------------------
# NUMBER FORMATTING
# --------------------------------------------------

def compact(value):
    value = safe_float(value)

    for threshold, suffix in (
        (1_000_000_000, "B"),
        (1_000_000, "M"),
        (1_000, "K")
    ):
        if value >= threshold:
            return f"{value / threshold:.1f}{suffix}"

    return f"{value:,.0f}"


# --------------------------------------------------
# MERGE BAND STATISTICS
# --------------------------------------------------

def merge_band_stats(bands, summaries):

    lookup = {
        row.get("band_name", ""): row
        for row in summaries
    }

    merged = []

    for band in bands:
        item = dict(band)

        item.update({
            key: value
            for key, value in lookup.get(
                band.get("band_name", ""), {}
            ).items()
            if key != "band_name"
        })

        merged.append(item)

    return merged


# --------------------------------------------------
# VIDEO DATAFRAME LOADER
# --------------------------------------------------

def load_videos_df():
    """Load cleaned videos as a typed Pandas DataFrame."""

    import pandas as pd

    df = pd.read_csv(
        VIDEOS_PATH,
        encoding="utf-8-sig"
    )

    df["published_date"] = pd.to_datetime(
        df["published_date"],
        errors="coerce"
    )

    for column in (
        "view_count",
        "like_count",
        "comment_count",
        "engagement_rate"
    ):
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    df["is_short"] = df["video_title"].str.contains(
        "#shorts|#short",
        case=False,
        na=False
    )

    return df
