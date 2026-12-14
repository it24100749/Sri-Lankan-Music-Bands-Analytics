import streamlit as st

def render_sidebar():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');
    html, body, .stApp { font-family:'Poppins',sans-serif; }
    [data-testid="stAppViewContainer"], .stApp { background:#09090F !important; color:#F4F1FA !important; }
    [data-testid="stHeader"] { background:rgba(9,9,15,.94) !important; }
    section[data-testid="stSidebar"] { background:linear-gradient(180deg,#10101B,#171126 60%,#21102F) !important; border-right:1px solid #292238; }
    section[data-testid="stSidebar"] > div { background:transparent !important; }
    section[data-testid="stSidebar"] p, section[data-testid="stSidebar"] label { color:#D9D3E7; }
    section[data-testid="stSidebar"] a[data-testid="stSidebarNavLink"] { border-radius:11px; padding:11px 13px; margin:5px 0; color:#D9D3E7 !important; font-size:13px; transition:all .22s ease; }
    section[data-testid="stSidebar"] a[data-testid="stSidebarNavLink"]:hover { background:#29213B !important; color:white !important; transform:translateX(3px); }
    section[data-testid="stSidebar"] a[data-testid="stSidebarNavLink"][aria-current="page"] { background:linear-gradient(100deg,#7138C8,#B02B91) !important; color:white !important; font-weight:700; }
    section[data-testid="stSidebar"] hr { border-color:#332943 !important; }
    .sidebar-brand { text-align:center; padding:13px 5px 19px; }
    .sidebar-logo { font-size:35px; margin-bottom:7px; }
    .sidebar-brand-name { color:white; font-size:16px; font-weight:800; letter-spacing:.5px; }
    .sidebar-country { color:#BBA8D8; font-size:10px; letter-spacing:2.5px; margin-top:5px; }
    .sidebar-label { color:#A995C9; font-size:10px; font-weight:700; letter-spacing:1.6px; margin:8px 0; }
    .sidebar-footer { color:#9C91AF; font-size:10px; text-align:center; padding:14px 4px; line-height:1.8; }
    .block-container { max-width:1350px; padding-top:2rem; padding-bottom:3rem; }
    h1,h2,h3,h4,p,label { color:#F0ECF7; }
    [data-testid="stCaptionContainer"] { color:#A9A1B8 !important; }
    /* Select boxes */
div[data-baseweb="select"] > div {
    background-color: #171521 !important;
    border: 1px solid #49345E !important;
}

/* Selected text */
div[data-baseweb="select"] span,
div[data-baseweb="select"] input {
    color: #FFFFFF !important;
}

/* Dropdown menu */
div[data-baseweb="popover"],
ul[data-baseweb="menu"] {
    background-color: #20182B !important;
}

/* Dropdown options */
li[role="option"] {
    background-color: #20182B !important;
    color: #FFFFFF !important;
}

/* Hovered option */
li[role="option"]:hover {
    background-color: #49345E !important;
    color: #FFFFFF !important;
}

/* Search and text inputs */
div[data-baseweb="input"] > div,
div[data-baseweb="textarea"] > div {
    background-color: #171521 !important;
    border: 1px solid #49345E !important;
}

input, textarea {
    color: #FFFFFF !important;
}
    [data-testid="stMetric"] { background:#171521; border:1px solid #30283E; border-radius:13px; padding:12px 14px; }
    [data-testid="stMetricLabel"] { color:#AAA0BC !important; }
    [data-testid="stMetricValue"] { color:#F6F0FF !important; }
    [data-testid="stVerticalBlockBorderWrapper"] { background:#12111A !important; border:1px solid #30283E !important; border-radius:17px !important; }
    div[data-testid="stLinkButton"] a, div[data-testid="stDownloadButton"] button { background:linear-gradient(110deg,#7138C8,#B02B91) !important; color:white !important; border:none !important; border-radius:10px !important; }
    </style>
    """, unsafe_allow_html=True)

    st.sidebar.markdown("""
    <div class="sidebar-brand">
      <div class="sidebar-logo">🎵</div>
      <div class="sidebar-brand-name">MUSIC ANALYTICS</div>
      <div class="sidebar-country">SRI LANKA</div>
    </div>
    """, unsafe_allow_html=True)
    st.sidebar.markdown("---")
    st.sidebar.markdown('<div class="sidebar-label">MAIN NAVIGATION</div>', unsafe_allow_html=True)
    st.sidebar.markdown("---")
    st.sidebar.markdown("""
    <div class="sidebar-footer"><b>Sri Lankan Music Analytics</b><br>
    YouTube Data Analysis Project<br>Built with Python & Streamlit</div>
    """, unsafe_allow_html=True)
