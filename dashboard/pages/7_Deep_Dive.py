import streamlit as st
import plotly.express as px
from utils import load_videos_df, BAND_COLORS, compact
from sidebar import render_sidebar

st.set_page_config(page_title="Deep Dive | Music Analytics", page_icon="🧠", layout="wide")
render_sidebar()

st.markdown("""<style>
.page-header{background:linear-gradient(120deg,#24123F,#592A91,#A52A83);padding:28px 32px;border-radius:20px;margin-bottom:24px;border:1px solid #57336F}
.page-header h1{color:#fff;font-size:28px;font-weight:800;margin:0 0 7px}
.page-header p{color:#E8DDF3;font-size:13px;margin:0}
</style>
<div class="page-header"><h1>🧠 Deep Dive</h1><p>Release timing, audience engagement and how each band's catalogue performs over time.</p></div>""",
            unsafe_allow_html=True)

try:
    df = load_videos_df()
except FileNotFoundError as e:
    st.error(f"{e}\n\nRun `python run_pipeline.py` first."); st.stop()
if df.empty:
    st.warning("No video data."); st.stop()

bands = sorted(df["band_name"].unique())
chosen = st.multiselect("Bands", bands, default=bands)
d = df[df["band_name"].isin(chosen)].copy()
if d.empty:
    st.info("Select at least one band."); st.stop()

def style(fig, h=420):
    fig.update_layout(template="plotly_dark", paper_bgcolor="#0B0A12", plot_bgcolor="#11101B",
                      height=h, margin=dict(l=30, r=30, t=60, b=40))
    fig.update_xaxes(gridcolor="#333047"); fig.update_yaxes(gridcolor="#333047")
    return fig

k1, k2, k3, k4 = st.columns(4)
k1.metric("Videos", f"{len(d):,}")
k2.metric("Total views", compact(d["view_count"].sum()))
k3.metric("Median views / video", compact(d["view_count"].median()))
k4.metric("Median engagement", f"{d['engagement_rate'].median():.2f}%")

st.subheader("Views vs likes")
st.caption("Each dot is a video (log scales). Dots above the trend get more likes per view.")
fig = px.scatter(d.dropna(subset=["like_count"]), x="view_count", y="like_count", color="band_name",
                 color_discrete_map=BAND_COLORS, hover_name="video_title", log_x=True, log_y=True,
                 labels={"view_count": "Views", "like_count": "Likes", "band_name": "Band"})
st.plotly_chart(style(fig, 460), width="stretch")

st.subheader("Views by publication year")
yearly = d.dropna(subset=["published_date"]).assign(year=lambda x: x["published_date"].dt.year)
yearly = yearly.groupby(["year", "band_name"], as_index=False).agg(views=("view_count", "sum"), videos=("video_id", "count"))
fig = px.bar(yearly, x="year", y="views", color="band_name", color_discrete_map=BAND_COLORS,
             labels={"views": "Views of videos published that year", "year": "Year", "band_name": "Band"})
st.plotly_chart(style(fig), width="stretch")

c1, c2 = st.columns(2)
with c1:
    st.subheader("Upload day of week")
    dow = d.dropna(subset=["published_date"]).assign(day=lambda x: x["published_date"].dt.day_name())
    order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    cnt = dow.groupby("day").size().reindex(order, fill_value=0).reset_index(name="uploads")
    st.plotly_chart(style(px.bar(cnt, x="day", y="uploads", color_discrete_sequence=["#B02B91"])), width="stretch")
with c2:
    st.subheader("Engagement rate distribution")
    fig = px.box(d.dropna(subset=["engagement_rate"]), x="band_name", y="engagement_rate", color="band_name",
                 color_discrete_map=BAND_COLORS, labels={"engagement_rate": "Engagement (%)", "band_name": ""})
    fig.update_layout(showlegend=False)
    st.plotly_chart(style(fig), width="stretch")

st.subheader("Shorts vs regular videos")
st.caption("Shorts are detected from #shorts in the title, so this is an estimate.")
sv = d.groupby(["band_name", "is_short"], as_index=False).agg(videos=("video_id", "count"), avg_views=("view_count", "mean"))
sv["Type"] = sv["is_short"].map({True: "Short", False: "Regular"})
fig = px.bar(sv, x="band_name", y="avg_views", color="Type", barmode="group",
             color_discrete_map={"Short": "#F59E0B", "Regular": "#7138C8"},
             labels={"avg_views": "Average views", "band_name": ""})
st.plotly_chart(style(fig), width="stretch")

st.subheader("Download data")
st.download_button("⬇ Download filtered videos (CSV)", d.to_csv(index=False).encode("utf-8-sig"),
                   "filtered_videos.csv", "text/csv")
