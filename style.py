import streamlit as st

icon = "images/logo.jpeg"



#######Style
def styles():

    st.set_page_config(page_title="Fridge Sorter", page_icon = icon)
    
    st.markdown(
    """
    <style>
    .stApp {
        background-color: #fdfdfd;
        color: #510C76;
    }

    .block-container {
        padding-top: 0rem;
        max-width: 100%;
    }

    .top-navbar {
        background: linear-gradient(90deg, #510C76 0%, #6a1a8c 100%);
        color: white;
        padding: 18px 35px;
        display: flex;
    }

    .main-navbar {
        background-color: white;
        padding: 25px 35px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-bottom: 1px solid #e9e2ef;
    }

    .logo-text {
        color: #510C76;
        font-size: 24px;
        font-weight: 800;
    }

    .nav-links {
        display: flex;
        gap: 35px;
        color: #510C76;
        font-size: 17px;
        font-weight: 600;
    }

    .nav-links a {
        color: #510C76;
        text-decoration: none;
    }

    .hero-banner {
        position: relative;
        background-image:
            linear-gradient(
                90deg,
                rgba(81, 12, 118, 0.82) 0%,
                rgba(81, 12, 118, 0.68) 45%,
                rgba(81, 12, 118, 0.25) 100%
            ),
            url("https://www.stthomas.edu/_media-library/_images/about/1920x1080/stewardship-garden-students.jpg");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        min-height: 360px;
        display: flex;
        align-items: center;
        padding: 50px;
        overflow: hidden;
        border-radius: 0 0 16px 16px;
        box-shadow: 0 6px 18px rgba(81,12,118,0.12);
    }

    .hero-content h1 {
        color: white;
        font-size: clamp(2.3rem, 4vw, 4rem);
        font-weight: 700;
        margin: 0;
        line-height: 1.1;
    }

    .hero-content p {
        color: white;
        font-size: clamp(1rem, 1.6vw, 1.5rem);
        margin-top: 10px;
        font-weight: 500;
    }

    div.stButton > button {
        background-color: #111111;
        color: white;
        border: 1px solid #111111;
        border-radius: 10px;
        font-weight: 600;
        padding: 0.55rem 1rem;
        transition: all 0.2s ease;
    }

    div.stButton > button:hover {
        background-color: #2a2a2a;
        border-color: #2a2a2a;
        color: white;
    }

    /* pdf buttons, not the black ones */
    div[data-testid="stElementContainer"]:has(div[data-testid="stDownloadButton"]) {
        align-self: flex-end;
        width: fit-content;
        margin-top: 0.85rem;
    }

    div[data-testid="stDownloadButton"] {
        width: fit-content;
    }

    div.stDownloadButton button {
        background-color: #ffffff;
        color: #510C76;
        border: 1.5px solid #510C76;
        border-radius: 999px;
        font-weight: 700;
        font-size: 0.95rem;
        padding: 0.4rem 1.05rem 0.4rem 0.8rem;
        width: fit-content;
        transition: all 0.2s ease;
    }

    div.stDownloadButton button p,
    div.stDownloadButton button span {
        color: #510C76 !important;
        font-weight: 700;
        font-size: 0.95rem;
    }

    div.stDownloadButton button:hover {
        background-color: #510C76;
        border-color: #510C76;
        color: white;
    }

    div.stDownloadButton button:hover p,
    div.stDownloadButton button:hover span {
        color: white !important;
    }

    /* fridge download before any food is saved */
    div.stDownloadButton button:disabled,
    div.stDownloadButton button:disabled:hover {
        background-color: #f2f2f2;
        color: #9a9a9a;
        border-color: #d5d5d5;
        cursor: not-allowed;
    }

    div.stDownloadButton button:disabled p,
    div.stDownloadButton button:disabled span,
    div.stDownloadButton button:disabled:hover p,
    div.stDownloadButton button:disabled:hover span {
        color: #9a9a9a !important;
    }

    div[data-testid="stWidgetLabel"],
    div[data-testid="stWidgetLabel"] p,
    div[data-testid="stNumberInput"] label,
    div[data-testid="stNumberInput"] label p {
        color: #510C76 !important;
        font-weight: 600;
    }

    div[data-testid="stExpander"] summary,
    div[data-testid="stExpander"] summary p {
        color: #510C76 !important;
        font-weight: 600;
    }

    div[data-testid="stPopover"] button {
        background-color: white !important;
        color: #510C76 !important;
        border: 1px solid #d6c5e0 !important;
    }

    div[data-testid="stPopover"] button:hover {
        background-color: #f5eff8 !important;
        border-color: #6a1a8c !important;
    }

    div[data-testid="stPopoverBody"] {
        background-color: #ffffff !important;
        border: 1px solid #510C76;
        border-radius: 12px;
    }

    div[data-testid="stPopoverBody"] * {
        color: #510C76 !important;
    }

    div[data-testid="stPopoverBody"] hr {
        border-color: #d6c5e0;
    }

    .stMarkdown p {
        color: #510C76;
    }
    /* Fridge and pantry containers only */
    .st-key-fridge_box,
    .st-key-pantry_box {
        background-color: #eeeef2;
        border-radius: 15px;
        padding: 15px;
        border: 1px solid #d3d3d3;
        box-sizing: border-box;
        width: 100%;
    }

    /* Keep images inside their containers */
    .st-key-fridge_box img,
    .st-key-pantry_box img {
        max-width: 100%;
        height: auto;
    }

    .st-key-fridge_box div[data-testid="stSelectbox"] {
        width: 70% !important;
        max-width: 70% !important;
        box-sizing: border-box;
    }

    /* Fridge selection dropdown appearance */
    .st-key-fridge_box div[data-baseweb="select"] {
        width: 100% !important;
        max-width: 100% !important;
    }

    .st-key-fridge_box div[data-baseweb="select"] > div {
        background-color: #ffffff !important;
        border: 1px solid #d3d3d3;
        border-radius: 10px;
        min-height: 35px;
        box-sizing: border-box;
    }
    </style>
    """,
    unsafe_allow_html=True
    )

    # Purple Navigation Bar
    st.markdown(
        """
        <div class="top-navbar">
            <span>University of St. Thomas Sustainability</span>
            <span>Fridge Sort Application</span>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="main-navbar">
            <div class="logo-text">
                <img src = "https://th.bing.com/th/id/ODF.S7NFhRJUuuRBRcXcqGTn5A?w=32&h=32&qlt=90&pcl=fffffa&o=6&pid=1.2">
                University of St. Thomas
            </div>
            <div class="nav-links">
                <a href = "https://www.stthomas.edu/about/sustainability/" target = "_blank">
                    Sustainability
                </a>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="hero-banner">
            <div class="hero-content">
                <h1 style="color: white; text-shadow: 0 2px 10px rgba(0,0,0,0.25);">Fridge Friends, Sorting</h1>
                <p style="color: white; text-shadow: 0 2px 10px rgba(0,0,0,0.25);">Organize your fridge. Try and reduce food waste.</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )