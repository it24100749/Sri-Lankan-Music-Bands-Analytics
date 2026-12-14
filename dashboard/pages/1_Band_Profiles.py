import html
import streamlit as st
from utils import PROFILE_PATH, SUMMARY_PATH, IMAGE_DIR, BAND_IMAGES, load_csv, compact, merge_band_stats
from sidebar import render_sidebar

st.set_page_config(page_title="Band Profiles | Music Analytics",page_icon="🎸",layout="wide")
render_sidebar()

st.markdown("""
<style>
.page-header{background:linear-gradient(120deg,#24123F,#592A91,#A52A83);padding:28px 32px;border-radius:20px;margin-bottom:24px;border:1px solid #57336F}
.page-header h1{color:#fff;font-size:28px;font-weight:800;margin:0 0 7px}
.page-header p{color:#E8DDF3;font-size:13px;margin:0}
.profile-title{color:#F2EAFB;font-size:21px;font-weight:700;margin:10px 0}
.profile-desc{color:#B6ADC5;font-size:12px;line-height:1.7;min-height:52px}
.profile-chip{display:inline-block;padding:4px 10px;margin:3px 4px 3px 0;border-radius:999px;background:#251D32;color:#D4B5F4;border:1px solid #49345E;font-size:10px}
.profile-year{display:inline-block;padding:5px 10px;border-radius:20px;background:#38234F;color:#DCC4F7;font-size:10px}
div[data-testid="stImage"] img{height:280px;object-fit:cover;border-radius:10px}
</style>
""",unsafe_allow_html=True)

st.markdown('<div class="page-header"><h1>🎸 Band Profiles</h1><p>Explore the background, musical identity and YouTube performance of each selected band.</p></div>',unsafe_allow_html=True)

try:
    bands=merge_band_stats(load_csv(PROFILE_PATH),load_csv(SUMMARY_PATH))
except FileNotFoundError as error:
    st.error(str(error)); st.stop()

st.caption(f"{len(bands)} bands included in this analysis.")

for start in range(0,len(bands),2):
    columns=st.columns(2,gap="large")
    for column,band in zip(columns,bands[start:start+2]):
        name=band.get("band_name","Unknown band")
        image_name=BAND_IMAGES.get(name)
        image_path=IMAGE_DIR/image_name if image_name else None
        styles=[x.strip() for x in (band.get("music_style") or "").split(";") if x.strip()]
        chips="".join(f'<span class="profile-chip">{html.escape(x)}</span>' for x in styles)
        desc=html.escape(band.get("description",""))
        year=html.escape(band.get("formed_year") or "Not verified")
        with column:
            with st.container(border=True):
                if image_path and image_path.exists(): st.image(str(image_path),width="stretch")
                else: st.info(f"Photo not added yet: {name}")
                st.markdown(f'<div class="profile-title">{html.escape(name)}</div><span class="profile-year">Established: {year}</span><div style="margin-top:10px">{chips}</div><p class="profile-desc">{desc}</p>',unsafe_allow_html=True)
                st.markdown("**YouTube Performance**")
                a,b,c=st.columns(3)
                a.metric("Videos",compact(band.get("total_videos",0)))
                b.metric("Video views",compact(band.get("total_views",0)))
                c.metric("Likes",compact(band.get("total_likes",0)))
                website=(band.get("official_website") or "").strip()
                if website.startswith(("https://","http://")): st.link_button("Visit Official Website ↗",website)
