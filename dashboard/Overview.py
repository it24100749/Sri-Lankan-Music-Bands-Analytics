import html
import streamlit as st
from utils import PROFILE_PATH, SUMMARY_PATH, CHANNELS_PATH, IMAGE_DIR, BAND_IMAGES, load_csv, safe_int, compact
from sidebar import render_sidebar

st.set_page_config(page_title="Sri Lankan Music Analytics", page_icon="🎵", layout="wide")
render_sidebar()

st.markdown("""
<style>
@keyframes fadeUp { from{opacity:0;transform:translateY(18px)} to{opacity:1;transform:translateY(0)} }
.hero { position:relative;overflow:hidden;background:linear-gradient(120deg,#24123F,#592A91,#A52A83);border:1px solid #57336F;border-radius:23px;padding:42px 44px;margin-bottom:26px;box-shadow:0 15px 40px rgba(0,0,0,.28);animation:fadeUp .65s ease both; }
.hero:before,.hero:after { content:"";position:absolute;border-radius:50%;background:rgba(255,255,255,.07); }
.hero:before { width:250px;height:250px;right:-55px;top:-100px; }
.hero:after { width:150px;height:150px;right:170px;bottom:-95px; }
.hero-eyebrow { display:inline-block;background:rgba(255,255,255,.13);color:#F2DFFF;border-radius:30px;padding:6px 13px;font-size:11px;font-weight:700;letter-spacing:1px;margin-bottom:14px;position:relative;z-index:1; }
.hero h1 { color:white;font-size:2.45rem;font-weight:800;margin:0 0 10px;position:relative;z-index:1; }
.hero p { color:#E8DDF3;font-size:14px;line-height:1.8;max-width:690px;margin:0;position:relative;z-index:1; }
.section-title { color:#F3EDFC;font-size:1.55rem;font-weight:700;margin:28px 0 5px; }
.section-sub { color:#A9A1B8;font-size:13px;margin-bottom:18px; }
.stat-card { background:linear-gradient(145deg,#171521,#20182B);border:1px solid #382A49;border-radius:16px;padding:18px;min-height:105px;display:flex;align-items:center;gap:13px;transition:transform .25s ease,border-color .25s ease; }
.stat-card:hover { transform:translateY(-4px);border-color:#8651B8; }
.stat-icon { width:48px;height:48px;border-radius:14px;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg,#33224C,#492443);font-size:23px; }
.stat-value { color:white;font-size:1.55rem;font-weight:800; }
.stat-label { color:#AAA0BC;font-size:11px; }
.band-title { color:#F2EAFB;font-size:1.25rem;font-weight:700;margin:10px 0 5px; }
.band-description { color:#B6ADC5;font-size:12px;line-height:1.65;min-height:48px; }
.badge { display:inline-block;padding:5px 10px;border-radius:30px;background:#38234F;color:#DCC4F7;font-size:10px;font-weight:600; }
.chip { display:inline-block;padding:4px 9px;margin:3px 4px 3px 0;border-radius:30px;background:#251D32;color:#D4B5F4;border:1px solid #49345E;font-size:10px; }
.footer { text-align:center;color:#80768F;font-size:11px;margin-top:35px; }
div[data-testid="stImage"] img { height:280px;object-fit:cover;border-radius:12px; }
</style>
""", unsafe_allow_html=True)

try:
    bands = load_csv(PROFILE_PATH)
    summary = load_csv(SUMMARY_PATH)
    channels = load_csv(CHANNELS_PATH)
except FileNotFoundError as error:
    st.error(str(error))
    st.stop()

st.markdown("""
<div class="hero">
 <div class="hero-eyebrow">🎶 YOUTUBE ANALYTICS</div>
 <h1>Sri Lankan Music Bands Analytics</h1>
 <p>Explore the popularity and YouTube performance of selected Sri Lankan music bands. Discover band histories, compare performance, and explore popular music videos.</p>
</div>
""", unsafe_allow_html=True)

total_bands = len(bands)
total_videos = sum(safe_int(row.get("total_videos")) for row in summary)
total_views = sum(safe_int(row.get("total_views")) for row in summary)
avg_views = total_views // total_videos if total_videos else 0

def stat_card(icon, value, label):
    return f'<div class="stat-card"><div class="stat-icon">{icon}</div><div><div class="stat-value">{value}</div><div class="stat-label">{label}</div></div></div>'

total_subs = sum(safe_int(r.get('subscribers')) for r in channels)
c1,c2,c3,c4,c5 = st.columns(5)
c1.markdown(stat_card("🎸",total_bands,"Bands Covered"),unsafe_allow_html=True)
c2.markdown(stat_card("🎬",f"{total_videos:,}","Videos Analysed"),unsafe_allow_html=True)
c3.markdown(stat_card("👁️",compact(total_views),"Collected Video Views"),unsafe_allow_html=True)
c4.markdown(stat_card("📈",compact(avg_views),"Average Views per Video"),unsafe_allow_html=True)
c5.markdown(stat_card("👥",compact(total_subs),"Combined Subscribers"),unsafe_allow_html=True)

st.markdown('<div class="section-title">Meet the Bands</div><div class="section-sub">Discover some of Sri Lanka\'s popular music bands.</div>',unsafe_allow_html=True)

for start in range(0,len(bands),2):
    columns=st.columns(2,gap="large")
    for column,band in zip(columns,bands[start:start+2]):
        name=band.get("band_name","Unknown band")
        image_name=BAND_IMAGES.get(name)
        image_path=IMAGE_DIR/image_name if image_name else None
        styles=[x.strip() for x in (band.get("music_style") or "").split(";") if x.strip()]
        chips="".join(f'<span class="chip">{html.escape(x)}</span>' for x in styles)
        year=html.escape(band.get("formed_year") or "Not verified")
        with column:
            with st.container(border=True):
                if image_path and image_path.exists():
                    st.image(str(image_path),width="stretch")
                else:
                    st.info(f"Photo not added yet: {name}")
                st.markdown(f'<div class="band-title">{html.escape(name)}</div><span class="badge">Est. {year}</span><div style="margin-top:9px">{chips}</div><div class="band-description">{html.escape(band.get("description",""))}</div>',unsafe_allow_html=True)
                website=(band.get("official_website") or "").strip()
                if website.startswith(("https://","http://")):
                    st.link_button("Visit Official Website ↗",website)

st.markdown('<div class="footer">Built with Streamlit · Data collected using YouTube Data API v3</div>',unsafe_allow_html=True)
