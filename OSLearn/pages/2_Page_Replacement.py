import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from algorithms.page_replacement import fifo, lru
from components.frame_table import render_frame_table
from utils.styles import inject_css, hero, section, metric_card
from sample_data.samples import PAGE_SAMPLES

st.set_page_config(page_title="Page Replacement – OSLearn", page_icon="📄", layout="wide")
inject_css()
hero(
    "Page Replacement",
    "Trace FIFO and LRU page-replacement algorithms step by step and compare fault counts.",
    "📄",
)

# ── Session state ─────────────────────────────────────────────────────────────
if "pr_frames" not in st.session_state:
    st.session_state.pr_frames = 3
if "pr_pages" not in st.session_state:
    st.session_state.pr_pages = "1 2 3 4 1 2 5 1 2 3 4 5"

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        "<div style='font-size:1rem;font-weight:700;color:#1A1D24;margin-bottom:8px;padding-top:4px;'>⚙️ Input Configuration</div>",
        unsafe_allow_html=True,
    )
    section("📂 Sample Test Cases")
    for sample in PAGE_SAMPLES:
        if st.button(sample["name"], use_container_width=True, key=f"ps_{sample['name']}"):
            st.session_state.pr_frames = sample["frames"]
            st.session_state.pr_pages  = " ".join(str(p) for p in sample["pages"])
            st.rerun()

    section("🔢 Parameters")
    st.session_state.pr_frames = st.number_input(
        "Number of Frames", min_value=1, max_value=10,
        value=int(st.session_state.pr_frames)
    )
    st.session_state.pr_pages = st.text_area(
        "Page Reference String",
        value=st.session_state.pr_pages,
        help="Space-separated page numbers  e.g.  1 2 3 4 1 2 5",
        height=100,
    )

# ── Parse ─────────────────────────────────────────────────────────────────────
try:
    pages = [int(x) for x in st.session_state.pr_pages.strip().split()]
    if len(pages) == 0:
        raise ValueError
except Exception:
    st.error("⚠️ Invalid reference string. Enter space-separated integers e.g.  1 2 3 4 1 2 5")
    st.stop()

num_frames = int(st.session_state.pr_frames)

try:
    fifo_steps, fifo_faults, fifo_total = fifo(pages, num_frames)
    lru_steps,  lru_faults,  lru_total  = lru(pages,  num_frames)
except Exception as e:
    st.error(f"Simulation error: {e}")
    st.stop()


def show_page_results(pages, steps, faults, total, algo_name, color):
    hit_count  = len(pages) - total
    fault_rate = round(100 * total / len(pages), 1)

    c1, c2, c3 = st.columns(3)
    with c1: metric_card("Total References", len(pages))
    with c2: metric_card("Page Faults", total, color="orange")
    with c3: metric_card("Page Hits", hit_count)

    st.markdown(
        f"""
        <div style="margin:8px 0 4px;font-size:0.82rem;color:#8F9CAE;font-weight:500;">
            Fault Rate: {fault_rate}%
        </div>
        <div style="background:#E5ECF2;border-radius:8px;height:10px;overflow:hidden;">
            <div style="background:{color};width:{fault_rate}%;height:100%;border-radius:8px;"></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    section("Step-by-Step Frame Trace")
    html = render_frame_table(pages, steps, faults, num_frames, algo_name)
    st.markdown(html, unsafe_allow_html=True)

    st.markdown(
        """<div style="margin-top:10px;font-size:0.8rem;color:#8F9CAE;">
            <span style="display:inline-block;width:14px;height:14px;background:#F9911E;
                border-radius:3px;vertical-align:middle;margin-right:4px;"></span>Page Fault &nbsp;
            <span style="display:inline-block;width:14px;height:14px;background:#EAF3FF;
                border-radius:3px;vertical-align:middle;margin-right:4px;border:1px solid #C3DDF9;"></span>Page Hit &nbsp;
            <span style="display:inline-block;width:14px;height:14px;background:#FFF3E0;
                border-radius:3px;vertical-align:middle;margin-right:4px;border:2px solid #F9911E;"></span>Newly Loaded
        </div>""",
        unsafe_allow_html=True,
    )


tab1, tab2, tab3 = st.tabs(["🔵 FIFO", "🟢 LRU", "📊 Compare"])

with tab1:
    section("First-In First-Out (FIFO)")
    st.caption("Evicts the oldest loaded page. Simple but may suffer from Belady's anomaly.")
    show_page_results(pages, fifo_steps, fifo_faults, fifo_total, "FIFO", "#0077FF")

with tab2:
    section("Least Recently Used (LRU)")
    st.caption("Evicts the page not used for the longest time. Exploits temporal locality.")
    show_page_results(pages, lru_steps, lru_faults, lru_total, "LRU", "#00B7FE")

with tab3:
    section("Fault Count Comparison")
    algos      = ["FIFO", "LRU"]
    faults_lst = [fifo_total, lru_total]
    hits_lst   = [len(pages) - fifo_total, len(pages) - lru_total]

    fig = go.Figure()
    fig.add_trace(go.Bar(name="Page Faults", x=algos, y=faults_lst,
                          marker_color="#F9911E", text=faults_lst, textposition="outside"))
    fig.add_trace(go.Bar(name="Page Hits",   x=algos, y=hits_lst,
                          marker_color="#EAF3FF", text=hits_lst, textposition="outside",
                          marker_line=dict(color="#0077FF", width=1)))
    fig.update_layout(
        barmode="group",
        title=dict(text="FIFO vs LRU – Faults & Hits", font=dict(size=14, color="#1A1D24"), x=0),
        yaxis=dict(title="Count", showgrid=True, gridcolor="#E5ECF2"),
        plot_bgcolor="#F4F7FB", paper_bgcolor="#FFFFFF",
        height=330, margin=dict(l=10, r=10, t=55, b=40),
        legend=dict(orientation="h", y=1.12),
        font=dict(family="Inter, sans-serif"),
    )
    st.plotly_chart(fig, use_container_width=True)

    cmp_df = pd.DataFrame({
        "Algorithm":     algos,
        "Page Faults":   faults_lst,
        "Page Hits":     hits_lst,
        "Fault Rate (%)": [round(100 * f / len(pages), 1) for f in faults_lst],
    })
    st.dataframe(cmp_df, use_container_width=True, hide_index=True)

    winner = "FIFO" if fifo_total < lru_total else ("LRU" if lru_total < fifo_total else "Tie")
    st.markdown(
        f"<div style='margin-top:10px;'><span class='metric-pill'>🏆 Fewer Faults: <b>{winner}</b></span></div>",
        unsafe_allow_html=True,
    )

    with st.expander("ℹ️ Algorithm Explanations"):
        st.markdown("""
**FIFO (First-In First-Out)**
Maintains a queue; the oldest page is always evicted. Simple to implement.
Subject to **Belady's Anomaly** — more frames can sometimes *increase* faults.

**LRU (Least Recently Used)**
Evicts the page referenced furthest in the past.
Exploits **temporal locality** — recently used pages are likely needed soon.
Generally better than FIFO; not subject to Belady's Anomaly.

**Reading the trace table**
- Column header = page reference.  **Orange** header → fault;  **Blue** header → hit.
- Amber cell border = page just loaded into that frame slot.
        """)
