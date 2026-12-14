# 🎵 Sri Lankan Music Analytics

YouTube performance analysis of five Sri Lankan bands — **Marians, Gypsies, Flashback, NEWS (Sarith & Surith)** and **Avatar Band SL** — with a multi-page Streamlit dashboard.

Dataset: 1,250 videos · 5 channels · collected with the YouTube Data API v3.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python run_pipeline.py           # rebuild processed data + charts from data/raw
streamlit run dashboard/app.py   # open the dashboard
```

### Refreshing data from YouTube (optional)
1. `cp .env.example .env` and add your YouTube Data API v3 key.
2. `python run_pipeline.py --collect`

## Dashboard pages
| Page | What it shows |
|---|---|
| Home | KPIs and band cards |
| Band Profiles | History, genre, links and YouTube stats per band |
| Popularity Analysis | Views, engagement and summary table |
| Video Explorer | Search, filter, sort, paginate, CSV export |
| Top Videos | Most viewed videos with thumbnails |
| Advanced Analytics | Monthly upload trends and catalogue size |
| Channel Overview | Subscribers, lifetime views, views per subscriber |
| Deep Dive | Views vs likes, yearly views, upload weekday, engagement, Shorts vs regular |

## Project structure
```
src/            data pipeline (collect → clean → analyse → charts); config.py holds shared paths
dashboard/      Streamlit app (app.py, pages/, utils.py, sidebar.py, assets/)
data/raw        API output; data/processed  cleaned data, summaries, charts
notebooks/      01_exploratory_analysis.ipynb
tests/          pytest suite (python -m pytest)
run_pipeline.py one-command pipeline
```

## Pipeline order
`verify_youtube_channels` → `collect_band_videos` → `eda` → `data_cleaning` → `popularity_analysis` → `analyze_youtube_stats` → `visualize_popularity`

## Notes & limitations
- Metrics cover videos publicly available at collection time (2026-12-08); counts change daily.
- Engagement rate = (likes + comments) ÷ views, calculated only where likes and comments are visible.
- YouTube rounds subscriber counts; "Shorts" are detected from `#shorts` in titles (estimate).
- Marians shows 493 collected videos vs 492 on the channel statistic because of timing differences in the API.
- `formed_year` / `origin_city` are blank for Avatar Band SL (and origin for NEWS) because they could not be verified; fill them in `data/raw/bands.csv` and `dashboard/data/band_profiles.csv` when confirmed.
- Never commit `.env`; it is git-ignored.
