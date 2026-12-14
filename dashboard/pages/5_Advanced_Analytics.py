
import streamlit as st
import plotly.graph_objects as go
from collections import Counter, defaultdict
from datetime import datetime

from utils import VIDEOS_PATH, load_csv
from sidebar import render_sidebar


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Advanced Analytics",
    page_icon="📊",
    layout="wide"
)

render_sidebar()

st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
    }

    h1, h2, h3 {
        color: #F8FAFC;
    }

    div[data-baseweb="select"] > div {
        background-color: #1E1B2E;
        border: 1px solid #8B5CF6;
        color: white;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("Advanced Analytics")

st.caption(
    "Explore upload patterns and video performance "
    "across Sri Lankan music bands."
)

st.divider()


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

videos = load_csv(VIDEOS_PATH)

if not videos:
    st.warning("No video data available.")
    st.stop()


# --------------------------------------------------
# PREPARE MONTHLY UPLOAD DATA
# --------------------------------------------------

monthly = defaultdict(Counter)
total_uploads = Counter()

for video in videos:

    band = video.get("band_name", "").strip()

    if not band:
        continue

    total_uploads[band] += 1

    date_text = (
        video.get("published_date", "").strip()
        or video.get("published_at", "").strip()
    )

    try:
        date = datetime.strptime(date_text[:10], "%Y-%m-%d")

        month_key = date.strftime("%Y-%m")

        monthly[month_key][band] += 1

    except (ValueError, TypeError):
        continue


bands = sorted(total_uploads.keys())

years = sorted(
    {month[:4] for month in monthly},
    reverse=True
)


# --------------------------------------------------
# CHART COLOURS
# --------------------------------------------------

band_colors = {
    "Marians": "#A78BFA",
    "Gypsies": "#22D3EE",
    "Flashback": "#F59E0B",
    "NEWS (Sarith & Surith)": "#F472B6",
    "Avatar Band SL": "#34D399"
}


# --------------------------------------------------
# MONTHLY UPLOAD ACTIVITY
# --------------------------------------------------

st.subheader("Monthly Upload Activity")

if years:

    selected_year = st.selectbox(
        "Select Year",
        years,
        key="upload_year"
    )

    month_labels = [
        "Jan", "Feb", "Mar", "Apr",
        "May", "Jun", "Jul", "Aug",
        "Sep", "Oct", "Nov", "Dec"
    ]

    fig = go.Figure()

    for band in bands:

        counts = [
            monthly.get(
                f"{selected_year}-{month:02d}", {}
            ).get(band, 0)
            for month in range(1, 13)
        ]

        fig.add_trace(
            go.Scatter(
                x=month_labels,
                y=counts,
                name=band,
                mode="lines+markers",
                line=dict(
                    color=band_colors.get(band, "#A78BFA"),
                    width=3,
                    shape="spline"
                ),
                marker=dict(size=8),
                hovertemplate=(
                    "<b>%{fullData.name}</b><br>"
                    "Month: %{x}<br>"
                    "Uploaded Videos: %{y}"
                    "<extra></extra>"
                )
            )
        )

    fig.update_layout(
        template="plotly_dark",
        title=dict(
            text=f"Monthly Upload Trends - {selected_year}",
            font=dict(size=20, color="#F8FAFC")
        ),
        xaxis=dict(
            title="Month",
            categoryorder="array",
            categoryarray=month_labels
        ),
        yaxis=dict(
            title="Number of Uploaded Videos",
            rangemode="tozero",
            dtick=5,
            gridcolor="#333047"
        ),
        hovermode="x unified",
        legend=dict(
            title="Music Bands",
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0
        ),
        paper_bgcolor="#0B0A12",
        plot_bgcolor="#11101B",
        font=dict(color="#E5E7EB"),
        margin=dict(l=30, r=30, t=100, b=40),
        height=500
    )

    st.plotly_chart(
        fig,
        width="stretch",
        config={
            "displayModeBar": True,
            "scrollZoom": True
        }
    )

else:
    st.warning("No valid publication dates found.")


# --------------------------------------------------
# TOTAL UPLOADED VIDEOS
# --------------------------------------------------

st.divider()

st.subheader("Total Uploaded Videos by Band")

sorted_bands = sorted(
    total_uploads,
    key=lambda band: total_uploads[band],
    reverse=True
)

fig2 = go.Figure()

fig2.add_trace(
    go.Bar(
        x=sorted_bands,
        y=[total_uploads[band] for band in sorted_bands],
        marker=dict(
            color=[
                band_colors.get(band, "#A78BFA")
                for band in sorted_bands
            ],
            line=dict(
                color="#FFFFFF",
                width=0.5
            )
        ),
        text=[
            f"{total_uploads[band]:,}"
            for band in sorted_bands
        ],
        textposition="outside",
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Videos: %{y:,}"
            "<extra></extra>"
        )
    )
)

fig2.update_layout(
    template="plotly_dark",
    title="Total Videos Collected by Band",
    xaxis_title="Music Band",
    yaxis_title="Number of Videos",
    yaxis=dict(
        rangemode="tozero",
        gridcolor="#333047"
    ),
    paper_bgcolor="#0B0A12",
    plot_bgcolor="#11101B",
    font=dict(color="#E5E7EB"),
    showlegend=False,
    height=450,
    margin=dict(l=30, r=30, t=70, b=50)
)

st.plotly_chart(
    fig2,
    width="stretch",
    config={"displayModeBar": True}
)
