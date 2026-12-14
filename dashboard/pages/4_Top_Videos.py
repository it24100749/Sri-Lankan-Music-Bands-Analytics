import html
import re
import streamlit as st
from utils import VIDEOS_PATH,load_csv,safe_int,safe_float,compact
from sidebar import render_sidebar

st.set_page_config(page_title="Top Videos | Music Analytics",page_icon="🏆",layout="wide")
render_sidebar()

st.markdown("""
<style>
.page-header{background:linear-gradient(120deg,#24123F,#592A91,#A52A83);padding:28px 32px;border-radius:20px;margin-bottom:24px;border:1px solid #57336F}
.page-header h1{color:#fff;font-size:28px;font-weight:800;margin:0 0 7px}
.page-header p{color:#E8DDF3;font-size:13px;margin:0}
.rank-number{color:#D6B7FF;font-size:25px;font-weight:800;text-align:center;padding-top:8px}
.video-title{color:#F2EAFB;font-size:14px;font-weight:700;line-height:1.5}
.video-meta{color:#A9A1B8;font-size:11px;margin:6px 0 10px}
div[data-testid="stImage"] img{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:10px}
</style>
""",unsafe_allow_html=True)
st.markdown('<div class="page-header"><h1>🏆 Top Videos</h1><p>Discover the most-viewed videos in the collected YouTube dataset.</p></div>',unsafe_allow_html=True)

def get_youtube_id(video):
    video_id=(video.get("video_id") or "").strip()
    if re.fullmatch(r"[\w-]{11}",video_id): return video_id
    url=(video.get("video_url") or "").strip()
    patterns=[r"(?:youtube\.com/watch\?.*v=)([\w-]{11})",r"(?:youtu\.be/)([\w-]{11})",r"(?:youtube\.com/embed/)([\w-]{11})",r"(?:youtube\.com/shorts/)([\w-]{11})",r"(?:youtube\.com/live/)([\w-]{11})"]
    for pattern in patterns:
        match=re.search(pattern,url)
        if match: return match.group(1)
    return None

try: videos=load_csv(VIDEOS_PATH)
except FileNotFoundError as error: st.error(str(error)); st.stop()
if not videos: st.warning("No video records were found."); st.stop()

top_n=st.selectbox("Show top videos",[10,20,50],index=0)
ranked=sorted(videos,key=lambda r:safe_int(r.get("view_count")),reverse=True)

for rank,video in enumerate(ranked[:top_n],start=1):
    title=html.escape(video.get("video_title") or "Untitled video")
    band=html.escape(video.get("band_name") or "Unknown band")
    date=html.escape((video.get("published_date") or video.get("published_at") or "")[:10])
    views=safe_int(video.get("view_count")); likes=safe_int(video.get("like_count")); comments=safe_int(video.get("comment_count"))
    engagement=safe_float(video.get("engagement_rate"))
    url=(video.get("video_url") or "").strip()
    video_id=get_youtube_id(video)
    with st.container(border=True):
        image_col,rank_col,details_col=st.columns([1.25,.55,3.2],gap="medium")
        with image_col:
            if video_id: st.image(f"https://i.ytimg.com/vi/{video_id}/hqdefault.jpg",width="stretch")
            else: st.info("Thumbnail unavailable")
        with rank_col:
            st.markdown(f'<div class="rank-number">#{rank}</div>',unsafe_allow_html=True)
        with details_col:
            st.markdown(f'<div class="video-title">{title}</div><div class="video-meta">{band} · {date or "Date unavailable"}</div>',unsafe_allow_html=True)
            st.write(f"👁️ {compact(views)} views   ·   ❤️ {compact(likes)} likes   ·   💬 {compact(comments)} comments")
            if engagement>0: st.caption(f"Engagement rate: {engagement:.2f}%")
            if url.startswith(("https://","http://")): st.link_button("▶ Watch video",url)
st.caption("Rankings are based on view counts in your collected video dataset.")
