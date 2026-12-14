
import html
import re
import streamlit as st

from utils import VIDEOS_PATH, load_csv, safe_int, safe_float, compact
from sidebar import render_sidebar

st.set_page_config(
    page_title="Video Explorer | Music Analytics",
    page_icon="🔎",
    layout="wide"
)

render_sidebar()

# =========================
# CSS
# =========================

st.markdown("""
<style>
.page-header {
    background: linear-gradient(120deg,#24123F,#592A91,#A52A83);
    padding: 28px 32px;
    border-radius: 20px;
    margin-bottom: 24px;
}
.page-header h1 { color:white; font-size:28px; font-weight:800; }
.page-header p { color:#E8DDF3; font-size:13px; }

.video-title {
    color:#F2EAFB;
    font-size:15px;
    font-weight:700;
    line-height:1.5;
}
.video-meta { color:#A9A1B8; font-size:11px; }

/* White dropdowns with dark readable text */
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background-color:#FFFFFF !important;
    border:1px solid #60427D !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] span,
div[data-testid="stSelectbox"] div[data-baseweb="select"] input {
    color:#24123F !important;
    -webkit-text-fill-color:#24123F !important;
}

div[data-testid="stSelectbox"] svg {
    fill:#24123F !important;
}

/* Dropdown options */
div[data-baseweb="popover"],
div[data-baseweb="popover"] ul {
    background-color:#FFFFFF !important;
}

div[data-baseweb="popover"] li,
div[data-baseweb="popover"] [role="option"] {
    background-color:#FFFFFF !important;
    color:#24123F !important;
}

div[data-baseweb="popover"] li:hover,
div[data-baseweb="popover"] [role="option"]:hover {
    background-color:#EDE3FA !important;
    color:#24123F !important;
}

/* Search box */
div[data-testid="stTextInput"] input {
    background-color:#FFFFFF !important;
    color:#24123F !important;
    -webkit-text-fill-color:#24123F !important;
}

div[data-testid="stTextInput"] input::placeholder {
    color:#777777 !important;
    -webkit-text-fill-color:#777777 !important;
}

/* Pagination */
div[data-testid="stNumberInput"] input {
    background-color:#FFFFFF !important;
    color:#24123F !important;
    -webkit-text-fill-color:#24123F !important;
}

/* Thumbnails */
div[data-testid="stImage"] img {
    width:100%;
    aspect-ratio:16/9;
    object-fit:cover;
    border-radius:11px;
}

/* Metrics */
[data-testid="stMetric"] {
    background:#171521;
    border:1px solid #30283E;
    border-radius:10px;
    padding:10px;
}
[data-testid="stMetricLabel"] { color:#AAA0BC !important; }
[data-testid="stMetricValue"] { color:white !important; }
</style>
""", unsafe_allow_html=True)


# =========================
# PAGE HEADER
# =========================

st.markdown("""
<div class="page-header">
    <h1>🔎 Video Explorer</h1>
    <p>Search, filter and explore the collected YouTube videos and their performance.</p>
</div>
""", unsafe_allow_html=True)


# =========================
# LOAD DATA
# =========================

try:
    videos = load_csv(VIDEOS_PATH)
except FileNotFoundError as error:
    st.error(str(error))
    st.stop()

if not videos:
    st.warning("No video records found.")
    st.stop()


# =========================
# YOUTUBE ID
# =========================

def get_youtube_id(video):
    video_id = (video.get("video_id") or "").strip()

    if re.fullmatch(r"[\w-]{11}", video_id):
        return video_id

    url = video.get("video_url") or ""

    match = re.search(
        r"(?:youtube\.com/watch\?.*v=|youtu\.be/|youtube\.com/embed/|youtube\.com/shorts/|youtube\.com/live/)([\w-]{11})",
        url
    )

    return match.group(1) if match else None


# =========================
# FILTERS
# =========================

st.subheader("Find Videos")

band_names = sorted({
    (v.get("band_name") or "").strip()
    for v in videos if v.get("band_name")
})

fc, sc = st.columns([1, 2])

with fc:
    selected_band = st.selectbox(
        "Filter by band",
        ["All bands"] + band_names,
        key="band_filter_fixed"
    )

with sc:
    search_text = st.text_input(
        "Search video title",
        placeholder="Enter a song or video name...",
        key="video_search_fixed"
    )

sort_choice = st.selectbox(
    "Sort videos by",
    ["Most views", "Most likes", "Most comments", "Newest first"],
    key="video_sort_fixed"
)


# =========================
# FILTER AND SORT
# =========================

filtered = videos[:]

if selected_band != "All bands":
    filtered = [
        v for v in filtered
        if (v.get("band_name") or "").strip() == selected_band
    ]

if search_text.strip():
    query = search_text.strip().casefold()
    filtered = [
        v for v in filtered
        if query in (v.get("video_title") or "").casefold()
    ]

sort_keys = {
    "Most views": "view_count",
    "Most likes": "like_count",
    "Most comments": "comment_count"
}

if sort_choice in sort_keys:
    key = sort_keys[sort_choice]
    filtered.sort(
        key=lambda v: safe_int(v.get(key)),
        reverse=True
    )
else:
    filtered.sort(
        key=lambda v: v.get("published_at", ""),
        reverse=True
    )


# =========================
# PAGINATION
# =========================

st.markdown("---")
st.write(f"**{len(filtered):,} videos found**")

page_size = st.selectbox(
    "Videos per page",
    [10, 20, 50],
    key="page_size_fixed"
)

total_pages = max(1, (len(filtered) + page_size - 1) // page_size)

page_number = st.number_input(
    "Page",
    min_value=1,
    max_value=total_pages,
    value=1,
    key="page_number_fixed"
)

start = (page_number - 1) * page_size
visible = filtered[start:start + page_size]


# =========================
# VIDEO CARDS
# =========================

for index, video in enumerate(visible, start=start + 1):

    title = html.escape(video.get("video_title") or "Untitled video")
    band = html.escape(video.get("band_name") or "Unknown band")
    date = html.escape(
        (video.get("published_date") or video.get("published_at") or "")[:10]
    )

    views = safe_int(video.get("view_count"))
    likes = safe_int(video.get("like_count"))
    comments = safe_int(video.get("comment_count"))
    engagement = safe_float(video.get("engagement_rate"))

    video_url = (video.get("video_url") or "").strip()
    video_id = get_youtube_id(video)

    with st.container(border=True):
        image_col, details_col = st.columns([1.1, 2.9], gap="large")

        with image_col:
            if video_id:
                st.image(
                    f"https://i.ytimg.com/vi/{video_id}/hqdefault.jpg",
                    width="stretch"
                )
            else:
                st.info("Thumbnail unavailable")

        with details_col:
            st.markdown(
                f'<div class="video-title">{index}. {title}</div>'
                f'<div class="video-meta">{band} · {date or "Date unavailable"}</div>',
                unsafe_allow_html=True
            )

            a, b, c, d = st.columns(4)
            a.metric("Views", compact(views))
            b.metric("Likes", compact(likes))
            c.metric("Comments", compact(comments))
            d.metric(
                "Engagement",
                f"{engagement:.2f}%" if engagement > 0 else "N/A"
            )

            if video_url.startswith(("https://", "http://")):
                st.link_button("▶ Watch on YouTube", video_url)

if filtered:
    import csv, io
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(filtered[0].keys()))
    w.writeheader(); w.writerows(filtered)
    st.download_button("⬇ Download these results (CSV)", buf.getvalue().encode("utf-8-sig"),
                       "video_results.csv", "text/csv")

if not visible:
    st.info("No videos match your search. Try another filter.")

st.markdown("---")
st.caption("Sri Lankan Music Analytics | YouTube Data API v3")
