"""Run the analysis pipeline end to end.

    python run_pipeline.py            # offline: clean -> analyse -> charts (uses data/raw)
    python run_pipeline.py --collect  # also re-collect data from YouTube (needs API key)
"""
import subprocess
import sys
from pathlib import Path

SRC = Path(__file__).parent / "src"
OFFLINE = ["eda.py", "data_cleaning.py", "popularity_analysis.py",
           "analyze_youtube_stats.py", "visualize_popularity.py"]
ONLINE = ["verify_youtube_channels.py", "collect_band_videos.py"]

steps = (ONLINE if "--collect" in sys.argv else []) + OFFLINE
for step in steps:
    print(f"\n>>> {step}")
    if subprocess.run([sys.executable, step], cwd=SRC).returncode != 0:
        sys.exit(f"Pipeline stopped: {step} failed")
print("\nPipeline finished. Launch the dashboard with: streamlit run dashboard/app.py")
