import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from algorithms.scheduling import fcfs, sjf, round_robin, get_averages
from components.gantt import render_gantt
from utils.styles import inject_css, hero, section, metric_card
from sample_data.samples import SCHEDULING_SAMPLES

st.set_page_config(page_title="Process Scheduling – OSLearn", page_icon="🖥️", layout="wide")
inject_css()
hero(
    "Process Scheduling",
    "Visualize and compare FCFS, SJF, and Round Robin scheduling algorithms.",
    "🖥️",
)

# ── Session state ─────────────────────────────────────────────────────────────
if "sched_processes" not in st.session_state:
    st.session_state.sched_processes = [
        {"pid": "P1", "arrival": 0, "burst": 5},
        {"pid": "P2", "arrival": 1, "burst": 3},
        {"pid": "P3", "arrival": 2, "burst": 8},
    ]
if "sched_quantum" not in st.session_state:
    st.session_state.sched_quantum = 2

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        "<div style='font-size:1rem;font-weight:700;color:#1A1D24;margin-bottom:8px;padding-top:4px;'>⚙️ Input Configuration</div>",
        unsafe_allow_html=True,
    )
    section("📂 Sample Test Cases")
    for sample in SCHEDULING_SAMPLES:
        if st.button(sample["name"], use_container_width=True, key=f"s_{sample['name']}"):
            st.session_state.sched_processes = [p.copy() for p in sample["processes"]]
            st.session_state.sched_quantum = sample["quantum"]
            st.rerun()

    section("➕ Manage Processes")
    col_add, col_clear = st.columns(2)
    with col_add:
        if st.button("Add Process", use_container_width=True):
            next_idx = len(st.session_state.sched_processes) + 1
            st.session_state.sched_processes.append(
                {"pid": f"P{next_idx}", "arrival": 0, "burst": 1}
            )
            st.rerun()
    with col_clear:
        if st.button("Clear All", use_container_width=True):
            st.session_state.sched_processes = []
            st.rerun()

    section("📋 Process List")
    updated = []
    for i, p in enumerate(st.session_state.sched_processes):
        with st.expander(f"{p['pid']}", expanded=False):
            pid = st.text_input("PID", value=p["pid"], key=f"pid_{i}")
            arr = st.number_input("Arrival Time", min_value=0, value=int(p["arrival"]), key=f"arr_{i}")
            bur = st.number_input("Burst Time", min_value=1, value=int(p["burst"]), key=f"bur_{i}")
            delete = st.button("🗑 Remove", key=f"del_{i}", use_container_width=True)
            if not delete:
                updated.append({"pid": pid, "arrival": int(arr), "burst": int(bur)})
    st.session_state.sched_processes = updated

    section("⏱ Round Robin Quantum")
    st.session_state.sched_quantum = st.number_input(
        "Time Quantum", min_value=1, value=int(st.session_state.sched_quantum)
    )

# ── Main ──────────────────────────────────────────────────────────────────────
processes = st.session_state.sched_processes
quantum = int(st.session_state.sched_quantum)

if len(processes) == 0:
    st.info("➕ Add at least one process using the sidebar.")
    st.stop()

pids = [p["pid"].strip() for p in processes]
if len(pids) != len(set(pids)):
    st.error("⚠️ Process IDs must be unique. Please fix duplicate PIDs in the sidebar.")
    st.stop()

processes = [{"pid": p["pid"].strip(), "arrival": int(p["arrival"]), "burst": int(p["burst"])} for p in processes]

try:
    fcfs_blocks, fcfs_df = fcfs(processes)
    sjf_blocks, sjf_df   = sjf(processes)
    rr_blocks,  rr_df    = round_robin(processes, quantum)
except Exception as e:
    st.error(f"Simulation error: {e}")
    st.stop()

fcfs_avg = get_averages(fcfs_df)
sjf_avg  = get_averages(sjf_df)
rr_avg   = get_averages(rr_df)


def show_results(blocks, df, avg, algo_name):
    # Gantt chart
    fig = render_gantt(blocks, title=f"{algo_name} – Gantt Chart")
    if fig:
        st.plotly_chart(fig, use_container_width=True)

    # Results table — all columns must be numeric (no "—" strings)
    disp = df[["Process", "Arrival", "Burst", "Finish", "Waiting Time", "Turnaround Time"]].copy()
    disp = disp.rename(columns={"Waiting Time": "WT", "Turnaround Time": "TAT"})
    st.dataframe(disp, use_container_width=True, hide_index=True)

    # Average row shown as styled metrics only
    c1, c2 = st.columns(2)
    with c1:
        metric_card("Avg Waiting Time", avg["avg_wt"], "units")
    with c2:
        metric_card("Avg Turnaround Time", avg["avg_tat"], "units")


tab1, tab2, tab3, tab4 = st.tabs(["🔵 FCFS", "🟢 SJF", "🟠 Round Robin", "📊 Compare All"])

with tab1:
    section("First Come First Served (FCFS)")
    st.caption("Processes are executed in arrival order. Simple but may cause convoy effect.")
    show_results(fcfs_blocks, fcfs_df, fcfs_avg, "FCFS")

with tab2:
    section("Shortest Job First – Non-Preemptive (SJF)")
    st.caption("The process with the shortest burst time is selected from all arrived processes.")
    show_results(sjf_blocks, sjf_df, sjf_avg, "SJF")

with tab3:
    section(f"Round Robin  (Quantum = {quantum})")
    st.caption(f"Each process gets a fixed time slice of {quantum} unit(s). Ensures fairness.")
    show_results(rr_blocks, rr_df, rr_avg, "Round Robin")

with tab4:
    section("Side-by-Side Comparison")
    algos    = ["FCFS", "SJF", f"RR (Q={quantum})"]
    avg_wts  = [fcfs_avg["avg_wt"], sjf_avg["avg_wt"], rr_avg["avg_wt"]]
    avg_tats = [fcfs_avg["avg_tat"], sjf_avg["avg_tat"], rr_avg["avg_tat"]]

    fig_cmp = go.Figure()
    fig_cmp.add_trace(go.Bar(name="Avg WT",  x=algos, y=avg_wts,
                             marker_color="#0077FF", text=avg_wts, textposition="outside"))
    fig_cmp.add_trace(go.Bar(name="Avg TAT", x=algos, y=avg_tats,
                             marker_color="#00B7FE", text=avg_tats, textposition="outside"))
    fig_cmp.update_layout(
        barmode="group",
        title=dict(text="Average Metrics Comparison", font=dict(size=14, color="#1A1D24"), x=0),
        yaxis=dict(title="Time Units", showgrid=True, gridcolor="#E5ECF2"),
        plot_bgcolor="#F4F7FB", paper_bgcolor="#FFFFFF",
        legend=dict(orientation="h", y=1.12),
        height=340, margin=dict(l=10, r=10, t=55, b=40),
        font=dict(family="Inter, sans-serif"),
    )
    st.plotly_chart(fig_cmp, use_container_width=True)

    cmp_df = pd.DataFrame({"Algorithm": algos, "Avg WT": avg_wts, "Avg TAT": avg_tats})
    st.dataframe(cmp_df, use_container_width=True, hide_index=True)

    best_wt  = algos[avg_wts.index(min(avg_wts))]
    best_tat = algos[avg_tats.index(min(avg_tats))]
    st.markdown(
        f"<div style='margin-top:10px;'>"
        f"<span class='metric-pill'>🏆 Best Avg WT: <b>{best_wt}</b> ({min(avg_wts)})</span>&nbsp;"
        f"<span class='metric-pill'>🏆 Best Avg TAT: <b>{best_tat}</b> ({min(avg_tats)})</span>"
        f"</div>",
        unsafe_allow_html=True,
    )

    with st.expander("ℹ️ Algorithm Explanations"):
        st.markdown("""
**FCFS (First Come First Served)**
Processes queue in arrival order. Simple and fair by arrival, but long jobs block shorter ones *(convoy effect)*.

**SJF (Shortest Job First – Non-preemptive)**
Picks the shortest-burst arrived process at each scheduling decision. Optimal average waiting time, but can *starve* long jobs.

**Round Robin**
Gives each process a fixed time quantum in cyclic rotation. Prevents starvation; best for interactive/time-sharing systems.
Higher quantum → behaves like FCFS. Lower quantum → more context-switch overhead.
        """)
