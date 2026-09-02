"""Global CSS injection with OSLearn brand palette."""
import streamlit as st


def inject_css():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

        /* ── Brand color tokens ─────────────────────────────────────────── */
        :root {
            --primary-blue:   #0077FF;
            --primary-blue2:  #0084FF;
            --sky-blue:       #00B7FE;
            --alert-orange:   #F9911E;
            --light-blue:     #EAF3FF;
            --white:          #FFFFFF;
            --off-white:      #F4F7FB;
            --border-gray:    #E5ECF2;
            --text-primary:   #1A1D24;
            --text-secondary: #8F9CAE;
        }

        /* ── Base ───────────────────────────────────────────────────────── */
        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif !important;
        }
        .stApp {
            background-color: #F4F7FB;
        }

        /* ── Sidebar ────────────────────────────────────────────────────── */
        section[data-testid="stSidebar"] {
            background-color: #FFFFFF !important;
            border-right: 1px solid #E5ECF2;
        }
        section[data-testid="stSidebar"] > div {
            background-color: #FFFFFF !important;
        }
        /* Sidebar nav links (page switcher) */
        [data-testid="stSidebarNav"] {
            background-color: #FFFFFF !important;
            padding: 0.5rem 0;
        }
        [data-testid="stSidebarNav"] li {
            list-style: none;
        }
        [data-testid="stSidebarNav"] a,
        [data-testid="stSidebarNav"] a span {
            color: #1A1D24 !important;
            font-weight: 500 !important;
            font-size: 0.92rem !important;
        }
        [data-testid="stSidebarNav"] a:hover {
            background: #EAF3FF !important;
            border-radius: 8px;
        }
        [data-testid="stSidebarNav"] a[aria-current="page"],
        [data-testid="stSidebarNavLink"][aria-selected="true"] {
            background: #EAF3FF !important;
            border-radius: 8px;
        }
        [data-testid="stSidebarNavLink"] span {
            color: #0077FF !important;
        }

        /* ── Hero banner ────────────────────────────────────────────────── */
        .hero-banner {
            background: linear-gradient(135deg, #0077FF 0%, #00B7FE 100%);
            border-radius: 14px;
            padding: 1.6rem 2rem;
            margin-bottom: 1.4rem;
            color: white;
        }
        .hero-banner h1 { color: white; margin:0; font-size:1.75rem; font-weight:700; }
        .hero-banner p  { color: rgba(255,255,255,0.88); margin:0.35rem 0 0; font-size:0.95rem; }

        /* ── Section headers ────────────────────────────────────────────── */
        .section-header {
            color: #1A1D24;
            font-size: 1.05rem;
            font-weight: 700;
            margin: 1.1rem 0 0.5rem;
            padding-bottom: 0.3rem;
            border-bottom: 2px solid #EAF3FF;
        }

        /* ── Cards ──────────────────────────────────────────────────────── */
        .info-card {
            background: #FFFFFF;
            border: 1px solid #E5ECF2;
            border-radius: 12px;
            padding: 1.2rem 1.4rem;
            margin-bottom: 1rem;
        }

        /* ── Metric pills ───────────────────────────────────────────────── */
        .metric-pill {
            display:inline-block;
            background: #EAF3FF;
            color: #0077FF;
            font-weight: 600;
            font-size: 0.85rem;
            padding: 4px 14px;
            border-radius: 20px;
            margin: 3px;
            border: 1px solid #C3DDF9;
        }
        .metric-pill-orange {
            background: #FFF3E0;
            color: #E65100;
            border-color: #FFCC80;
        }

        /* ── Buttons ────────────────────────────────────────────────────── */
        .stButton > button {
            background: #0077FF !important;
            color: white !important;
            border: none !important;
            border-radius: 8px !important;
            font-weight: 600 !important;
            transition: background 0.2s ease !important;
        }
        .stButton > button:hover {
            background: #0084FF !important;
            box-shadow: 0 4px 12px rgba(0,119,255,0.25) !important;
        }

        /* ── Tabs ───────────────────────────────────────────────────────── */
        .stTabs [data-baseweb="tab"] {
            color: #8F9CAE;
            font-weight: 500;
            padding: 8px 20px;
        }
        .stTabs [data-baseweb="tab"][aria-selected="true"] {
            color: #0077FF !important;
            font-weight: 700;
        }

        /* ── Input fields ───────────────────────────────────────────────── */
        .stTextInput input, .stNumberInput input {
            border: 1px solid #E5ECF2 !important;
            border-radius: 8px !important;
            background: #F4F7FB !important;
        }
        .stTextInput input:focus, .stNumberInput input:focus {
            border-color: #0077FF !important;
        }

        hr { border-color: #E5ECF2; }
        </style>
        """,
        unsafe_allow_html=True,
    )


def hero(title, subtitle, icon="🖥️"):
    st.markdown(
        f"""
        <div class="hero-banner">
            <h1>{icon} {title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def section(label):
    st.markdown(f'<div class="section-header">{label}</div>', unsafe_allow_html=True)


def metric_card(label, value, unit="", color="blue"):
    border = "#0077FF" if color == "blue" else "#F9911E"
    bg = "#EAF3FF" if color == "blue" else "#FFF3E0"
    col = "#0077FF" if color == "blue" else "#E65100"
    st.markdown(
        f"""
        <div style="background:#FFFFFF;border:1px solid #E5ECF2;border-top:3px solid {border};
                    border-radius:10px;padding:0.9rem 1rem;text-align:center;margin-bottom:0.5rem;">
            <div style="color:#8F9CAE;font-size:0.78rem;font-weight:500;margin-bottom:4px;">{label}</div>
            <div style="color:{col};font-size:1.6rem;font-weight:700;">{value}
                <span style="font-size:0.8rem;color:#8F9CAE;margin-left:3px;">{unit}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
