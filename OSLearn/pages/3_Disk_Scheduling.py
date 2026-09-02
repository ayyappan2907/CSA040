import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
import pandas as pd

from algorithms.disk_scheduling import fcfs_disk, sstf, scan
from components.seek_chart import render_seek_chart, render_seek_comparison
from utils.styles import inject_css, hero, section, metric_card
from sample_data.samples import DISK_SAMPLES

st.set_page_config(page_title="Disk Scheduling – OSLearn", page_icon="💾", layout="wide")
inject_css()
hero(
    "Disk Scheduling",
    "Compare FCFS, SSTF, and SCAN disk scheduling — seek sequences and total seek distances.",
    "💾",
)

# ── Session state ─────────────────────────────────────────────────────────────
if "disk_requests"  not in st.session_state:
    st.session_state.disk_requests  = "98 183 37 122 14 124 65 67"
if "disk_head"      not in st.session_state:
    st.session_state.disk_head      = 53
if "disk_direction" not in st.session_state:
    st.session_state.disk_direction = "right"

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        "<div style='font-size:1rem;font-weight:700;color:#1A1D24;margin-bottom:8px;padding-top:4px;'>⚙️ Input Configuration</div>",
        unsafe_allow_html=True,
    )
    section("📂 Sample Test Cases")
    for sample in DISK_SAMPLES:
        if st.button(sample["name"], use_container_width=True, key=f"ds_{sample['name']}"):
            st.session_state.disk_requests  = " ".join(str(r) for r in sample["requests"])
            st.session_state.disk_head      = sample["head"]
            st.session_state.disk_direction = sample["direction"]
            st.rerun()

    section("⚙️ Parameters")
    st.session_state.disk_requests = st.text_input(
        "Disk Request Queue",
        value=st.session_state.disk_requests,
        help="Space-separated cylinder numbers  e.g.  98 183 37 122",
    )
    st.session_state.disk_head = st.number_input(
        "Initial Head Position", min_value=0,
        value=int(st.session_state.disk_head)
    )
    dir_idx = 0 if st.session_state.disk_direction == "right" else 1
    direction = st.radio(
        "SCAN Initial Direction",
        options=["right", "left"],
        index=dir_idx,
        help="Direction SCAN moves first (right = toward higher cylinders)",
    )
    st.session_state.disk_direction = direction

# ── Parse ─────────────────────────────────────────────────────────────────────
try:
    requests = [int(x) for x in st.session_state.disk_requests.strip().split()]
    if len(requests) == 0:
        raise ValueError
except Exception:
    st.error("⚠️ Invalid request queue. Enter space-separated integers e.g.  98 183 37 122")
    st.stop()

head      = int(st.session_state.disk_head)
direction = st.session_state.disk_direction

try:
    fcfs_seq, fcfs_seek = fcfs_disk(requests, head)
    sstf_seq, sstf_seek = sstf(requests, head)
    scan_seq, scan_seek = scan(requests, head, direction)
except Exception as e:
    st.error(f"Simulation error: {e}")
    st.stop()


def show_disk_results(seq, total, algo_name, color):
    c1, c2 = st.columns(2)
    with c1: metric_card("Total Seek Distance", total, "cylinders")
    with c2: metric_card("Requests Serviced", len(seq) - 1)

    section("Seek Sequence")
    rows = [{"Step": i, "From": seq[i-1], "To": seq[i],
             "Seek Distance": abs(seq[i] - seq[i-1])} for i in range(1, len(seq))]
    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    section("Seek Path Visualization")
    fig = render_seek_chart(seq, algo_name=algo_name, color=color)
    st.plotly_chart(fig, use_container_width=True)


tab1, tab2, tab3, tab4 = st.tabs(["🔵 FCFS", "🟢 SSTF", "🟠 SCAN", "📊 Compare"])

with tab1:
    section("First Come First Served (FCFS)")
    st.caption("Services requests in arrival order. Fair but head may bounce across the disk.")
    show_disk_results(fcfs_seq, fcfs_seek, "FCFS", "#0077FF")

with tab2:
    section("Shortest Seek Time First (SSTF)")
    st.caption("Greedy — always picks the nearest request. Low seek time but may starve far requests.")
    show_disk_results(sstf_seq, sstf_seek, "SSTF", "#00B7FE")

with tab3:
    section(f"SCAN – LOOK Variant  (Direction: {direction})")
    st.caption(
        f"Head sweeps {'→ higher' if direction=='right' else '→ lower'} cylinders, "
        "services all requests in that direction, then reverses. Bounded wait time."
    )
    show_disk_results(scan_seq, scan_seek, "SCAN", "#F9911E")

with tab4:
    section("Total Seek Distance Comparison")
    results_dict = {"FCFS": fcfs_seek, "SSTF": sstf_seek, "SCAN": scan_seek}
    st.plotly_chart(render_seek_comparison(results_dict), use_container_width=True)

    cmp_df = pd.DataFrame({
        "Algorithm":           list(results_dict.keys()),
        "Total Seek Distance": list(results_dict.values()),
        "Seek Order": [
            " → ".join(str(s) for s in fcfs_seq),
            " → ".join(str(s) for s in sstf_seq),
            " → ".join(str(s) for s in scan_seq),
        ],
    })
    st.dataframe(cmp_df, use_container_width=True, hide_index=True)

    best = min(results_dict, key=results_dict.get)
    st.markdown(
        f"<div style='margin-top:10px;'>"
        f"<span class='metric-pill'>🏆 Least Seek Distance: <b>{best}</b> ({results_dict[best]} cylinders)</span>"
        f"</div>",
        unsafe_allow_html=True,
    )

    with st.expander("ℹ️ Algorithm Explanations"):
        st.markdown("""
**FCFS** — Requests served in queue order. Simple, starvation-free, but inefficient (head bounces).

**SSTF** — Nearest-first greedy strategy. Best throughput in most cases but can *starve* distant requests.

**SCAN (LOOK variant)** — Elevator-style sweep. Head moves in one direction servicing all requests, then reverses.
Provides fair, bounded wait times. Preferred in real operating systems.

**Key trade-off:** SSTF minimises seek distance; SCAN balances throughput with fairness.
        """)
