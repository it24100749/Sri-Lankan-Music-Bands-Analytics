import streamlit as st
import plotly.graph_objects as go
from utils import CHANNELS_PATH, load_csv, safe_int, safe_float, compact, BAND_COLORS
from sidebar import render_sidebar

st.set_page_config(page_title="Channel Overview | Music Analytics", page_icon="📺", layout="wide")
render_sidebar()

st.markdown("""<style>
.page-header{background:linear-gradient(120deg,#24123F,#592A91,#A52A83);padding:28px 32px;border-radius:20px;margin-bottom:24px;border:1px solid #57336F}
.page-header h1{color:#fff;font-size:28px;font-weight:800;margin:0 0 7px}
.page-header p{color:#E8DDF3;font-size:13px;margin:0}
</style>
<div class="page-header"><h1>📺 Channel Overview</h1><p>Official YouTube channel statistics: subscribers, lifetime views and catalogue size.</p></div>""",
            unsafe_allow_html=True)

try:
    rows = load_csv(CHANNELS_PATH)
except FileNotFoundError as e:
    st.error(f"{e}\n\nRun `python run_pipeline.py` first."); st.stop()
if not rows:
    st.warning("No channel data found."); st.stop()

for r in rows:
    r["subscribers"] = safe_int(r.get("subscribers"))
    r["total_views"] = safe_int(r.get("total_views"))
    r["video_count"] = safe_int(r.get("video_count"))
    r["average_views"] = safe_float(r.get("average_views"))
    r["views_per_sub"] = r["total_views"] / r["subscribers"] if r["subscribers"] else 0

a, b, c = st.columns(3)
a.metric("Channels", len(rows))
b.metric("Combined subscribers", compact(sum(r["subscribers"] for r in rows)))
c.metric("Combined lifetime views", compact(sum(r["total_views"] for r in rows)))

def bar(metric, title, ylabel):
    data = sorted(rows, key=lambda r: r[metric], reverse=True)
    fig = go.Figure(go.Bar(
        x=[r["band_name"] for r in data], y=[r[metric] for r in data],
        marker_color=[BAND_COLORS.get(r["band_name"], "#A78BFA") for r in data],
        text=[compact(r[metric]) for r in data], textposition="outside",
        hovertemplate="<b>%{x}</b><br>%{y:,.0f}<extra></extra>"))
    fig.update_layout(template="plotly_dark", title=title, yaxis_title=ylabel,
                      paper_bgcolor="#0B0A12", plot_bgcolor="#11101B", height=400,
                      margin=dict(l=30, r=30, t=60, b=40), showlegend=False)
    fig.update_yaxes(gridcolor="#333047", rangemode="tozero")
    st.plotly_chart(fig, width="stretch")

left, right = st.columns(2)
with left: bar("subscribers", "Subscribers", "Subscribers")
with right: bar("total_views", "Lifetime channel views", "Views")
left, right = st.columns(2)
with left: bar("average_views", "Average views per video (channel total ÷ videos)", "Views")
with right: bar("views_per_sub", "Lifetime views per subscriber", "Views / subscriber")

st.subheader("Channel table")
st.dataframe(
    [{"Band": r["band_name"], "Subscribers": r["subscribers"], "Total views": r["total_views"],
      "Videos": r["video_count"], "Avg views / video": round(r["average_views"])}
     for r in sorted(rows, key=lambda r: r["subscribers"], reverse=True)],
    width="stretch", hide_index=True)
st.caption("YouTube rounds subscriber counts to three significant figures, so they are approximate.")
