"""
OSLearn – Interactive OS Algorithm Trainer
Home / landing page
"""
import streamlit as st
from utils.styles import inject_css

st.set_page_config(
    page_title="OSLearn – OS Algorithm Trainer",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_css()

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="hero-banner" style="text-align:center;padding:2.5rem 2rem;">
        <div style="font-size:3.2rem;margin-bottom:0.5rem;">🎓</div>
        <h1 style="font-size:2.2rem;margin-bottom:0.5rem;">OSLearn</h1>
        <p style="font-size:1.05rem;max-width:620px;margin:0 auto;line-height:1.6;">
            Interactive Operating Systems Algorithm Trainer — visualize, practice, and compare
            CPU Scheduling, Page Replacement, and Disk Scheduling algorithms step by step.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Module cards ──────────────────────────────────────────────────────────────
st.markdown(
    "<div style='text-align:center;font-size:1.2rem;font-weight:700;color:#1A1D24;margin:0.5rem 0 1.2rem;'>Choose a Module</div>",
    unsafe_allow_html=True,
)

col1, col2, col3 = st.columns(3, gap="large")

pill = (
    "display:inline-block;background:#EAF3FF;color:#0077FF;"
    "font-size:0.73rem;font-weight:600;padding:2px 10px;"
    "border-radius:12px;margin:2px;border:1px solid #C3DDF9;"
)

def module_card(icon, title, description, algo_tags):
    tags_html = "".join(f'<span style="{pill}">{t}</span>' for t in algo_tags)
    st.markdown(
        f"""
        <div style="background:#FFFFFF;border:1px solid #E5ECF2;border-radius:14px;
                    padding:1.6rem 1.4rem;text-align:center;min-height:200px;
                    box-shadow:0 2px 8px rgba(0,0,0,0.04);">
            <div style="font-size:2.4rem;margin-bottom:0.5rem;">{icon}</div>
            <div style="font-size:1.05rem;font-weight:700;color:#1A1D24;margin-bottom:0.5rem;">{title}</div>
            <div style="font-size:0.86rem;color:#8F9CAE;line-height:1.55;margin-bottom:0.9rem;">{description}</div>
            {tags_html}
        </div>
        """,
        unsafe_allow_html=True,
    )

with col1:
    module_card(
        "🖥️", "Process Scheduling",
        "Gantt charts, waiting time, and turnaround time for FCFS, SJF, and Round Robin.",
        ["FCFS", "SJF", "Round Robin"],
    )
    st.page_link("pages/1_Process_Scheduling.py", label="Open Module →", use_container_width=True)

with col2:
    module_card(
        "📄", "Page Replacement",
        "Step-by-step frame traces and page-fault counts for FIFO and LRU algorithms.",
        ["FIFO", "LRU"],
    )
    st.page_link("pages/2_Page_Replacement.py", label="Open Module →", use_container_width=True)

with col3:
    module_card(
        "💾", "Disk Scheduling",
        "Seek sequences and total seek distances for FCFS, SSTF, and SCAN algorithms.",
        ["FCFS", "SSTF", "SCAN"],
    )
    st.page_link("pages/3_Disk_Scheduling.py", label="Open Module →", use_container_width=True)

# ── Feature grid ─────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.divider()
st.markdown(
    "<div style='text-align:center;font-size:1rem;font-weight:700;color:#1A1D24;margin:0.2rem 0 1rem;'>What You Can Do</div>",
    unsafe_allow_html=True,
)

features = [
    ("📥", "Enter Custom Inputs",     "Add processes, page strings, and disk queues for any scenario."),
    ("🧪", "Use Sample Data",         "3 ready-made test cases per module — load in one click."),
    ("📊", "Compare Algorithms",      "Side-by-side bar charts and winner highlights for every metric."),
    ("🔍", "Trace Every Step",        "Gantt charts, frame-by-frame tables, and seek-path charts."),
    ("💡", "Learn as You Go",         "Built-in algorithm explanations with key insights."),
    ("♻️", "Reproducible Results",   "Deterministic simulations — same input, same output, always."),
]

feat_cols = st.columns(3)
for i, (icon, title, desc) in enumerate(features):
    with feat_cols[i % 3]:
        st.markdown(
            f"""
            <div style="background:#FFFFFF;border:1px solid #E5ECF2;border-radius:10px;
                        padding:1rem 1.1rem;margin-bottom:0.8rem;">
                <div style="font-size:1.4rem;margin-bottom:0.25rem;">{icon}</div>
                <div style="font-weight:600;color:#1A1D24;font-size:0.9rem;margin-bottom:0.2rem;">{title}</div>
                <div style="font-size:0.81rem;color:#8F9CAE;line-height:1.5;">{desc}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(
    """
    <div style="text-align:center;color:#8F9CAE;font-size:0.8rem;padding:1rem 0;
                border-top:1px solid #E5ECF2;margin-top:0.5rem;">
        OSLearn &nbsp;·&nbsp; Built with Python &amp; Streamlit &nbsp;·&nbsp;
        <span style="color:#F9911E;font-weight:600;">Responsible Computing</span>:
        all steps are transparent and results are fully reproducible.
    </div>
    """,
    unsafe_allow_html=True,
)
