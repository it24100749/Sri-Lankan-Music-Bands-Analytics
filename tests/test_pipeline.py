import csv, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "dashboard"))
from utils import safe_int, safe_float, compact, BAND_IMAGES, load_csv, VIDEOS_PATH, SUMMARY_PATH


def test_helpers():
    assert safe_int("1,234") == 1234 and safe_int("") == 0 and safe_int(None) == 0
    assert safe_float("2.5") == 2.5 and safe_float("x") == 0.0
    assert compact(1_500_000) == "1.5M" and compact(950) == "950"


def test_band_images_exist_for_all_bands():
    for band in load_csv(ROOT / "data/raw/bands.csv"):
        name = BAND_IMAGES.get(band["band_name"])
        assert name and (ROOT / "dashboard/assets/bands" / name).exists(), band["band_name"]


def test_cleaned_videos_valid():
    rows = load_csv(VIDEOS_PATH)
    ids = [r["video_id"] for r in rows]
    assert len(ids) == len(set(ids)), "duplicate video IDs"
    assert all(safe_int(r["view_count"]) >= 0 for r in rows)


def test_summary_matches_videos():
    videos = load_csv(VIDEOS_PATH)
    for s in load_csv(SUMMARY_PATH):
        mine = [v for v in videos if v["band_name"] == s["band_name"]]
        assert len(mine) == int(s["total_videos"])
        assert sum(safe_int(v["view_count"]) for v in mine) == int(s["total_views"])
