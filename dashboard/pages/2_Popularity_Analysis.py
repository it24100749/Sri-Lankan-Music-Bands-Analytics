import html
import streamlit as st
from utils import SUMMARY_PATH,load_csv,safe_int,safe_float,compact
from sidebar import render_sidebar

st.set_page_config(page_title="Popularity Analysis | Music Analytics",page_icon="📊",layout="wide")
render_sidebar()

st.markdown("""
<style>
.page-header{background:linear-gradient(120deg,#24123F,#592A91,#A52A83);padding:28px 32px;border-radius:20px;margin-bottom:24px;border:1px solid #57336F}
.page-header h1{color:#fff;font-size:28px;font-weight:800;margin:0 0 7px}
.page-header p{color:#E8DDF3;font-size:13px;margin:0}
.chart-panel{background:#14121D;border:1px solid #30283E;border-radius:16px;padding:22px}
.chart-name{color:#EDE6F8;font-size:13px;font-weight:600}
.chart-value{color:#C7B6DD;font-size:12px}
.chart-track{height:11px;background:#292333;border-radius:20px;overflow:hidden;margin-top:7px}
.chart-fill{height:11px;background:linear-gradient(90deg,#7138C8,#B02B91);border-radius:20px}
.dark-table-wrap{overflow-x:auto;background:#14121D;border:1px solid #30283E;border-radius:14px;padding:8px}
.dark-table{width:100%;border-collapse:collapse;font-size:12px;color:#DAD3E5}
.dark-table th{background:#241B32;color:#EBDFFF;text-align:left;padding:12px;white-space:nowrap}
.dark-table td{border-top:1px solid #30283E;padding:12px;white-space:nowrap}
</style>
""",unsafe_allow_html=True)

st.markdown('<div class="page-header"><h1>📊 Popularity Analysis</h1><p>Compare the collected YouTube video performance of the selected Sri Lankan bands.</p></div>',unsafe_allow_html=True)

try: summary=load_csv(SUMMARY_PATH)
except FileNotFoundError as error: st.error(str(error)); st.stop()
if not summary: st.warning("The band popularity summary contains no records."); st.stop()

summary.sort(key=lambda r:safe_int(r.get("total_views")),reverse=True)
total_views=sum(safe_int(r.get("total_views")) for r in summary)
total_likes=sum(safe_int(r.get("total_likes")) for r in summary)
total_videos=sum(safe_int(r.get("total_videos")) for r in summary)
a,b,c=st.columns(3)
a.metric("Videos analysed",compact(total_videos))
b.metric("Collected video views",compact(total_views))
c.metric("Total likes",compact(total_likes))

st.subheader("Total views by band")
st.caption("Ranked by the sum of views across the collected videos.")
max_views=max((safe_int(r.get("total_views")) for r in summary),default=1) or 1
chart='<div class="chart-panel">'
for row in summary:
    name=html.escape(row.get("band_name","Unknown")); views=safe_int(row.get("total_views")); width=views/max_views*100
    chart+=f'<div style="margin-bottom:20px"><div style="display:flex;justify-content:space-between;gap:12px"><span class="chart-name">{name}</span><span class="chart-value">{compact(views)}</span></div><div class="chart-track"><div class="chart-fill" style="width:{width:.2f}%"></div></div></div>'
chart+='</div>'
st.markdown(chart,unsafe_allow_html=True)

st.subheader("Average engagement rate")
engagement=[(r.get("band_name","Unknown"),safe_float(r.get("average_engagement_rate"))) for r in summary]
engagement.sort(key=lambda x:x[1],reverse=True)
if any(rate>0 for _,rate in engagement):
    max_rate=max(rate for _,rate in engagement) or 1
    panel='<div class="chart-panel">'
    for name,rate in engagement:
        width=rate/max_rate*100
        panel+=f'<div style="margin-bottom:18px"><div style="display:flex;justify-content:space-between;gap:12px"><span class="chart-name">{html.escape(name)}</span><span class="chart-value">{rate:.2f}%</span></div><div class="chart-track"><div class="chart-fill" style="width:{width:.2f}%"></div></div></div>'
    panel+='</div>'
    st.markdown(panel,unsafe_allow_html=True)
else: st.info("Engagement-rate values are not available in the summary file.")

st.subheader("Band performance summary")
table='<div class="dark-table-wrap"><table class="dark-table"><thead><tr><th>Band</th><th>Videos</th><th>Total views</th><th>Average views</th><th>Likes</th><th>Comments</th><th>Avg. engagement</th></tr></thead><tbody>'
for r in summary:
    table+=f'<tr><td>{html.escape(r.get("band_name",""))}</td><td>{safe_int(r.get("total_videos")):,}</td><td>{safe_int(r.get("total_views")):,}</td><td>{safe_int(r.get("average_views")):,}</td><td>{safe_int(r.get("total_likes")):,}</td><td>{safe_int(r.get("total_comments")):,}</td><td>{safe_float(r.get("average_engagement_rate")):.2f}%</td></tr>'
table+='</tbody></table></div>'
st.markdown(table,unsafe_allow_html=True)
st.caption("Engagement rate is based on the available per-video engagement values in the processed dataset.")
