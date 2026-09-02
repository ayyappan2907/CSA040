"""
Predefined sample test cases for all three OS algorithm modules.
Each sample is a dict with keys matching the input form.
"""

# ─── Process Scheduling ─────────────────────────────────────────────────────

SCHEDULING_SAMPLES = [
    {
        "name": "Sample 1 – Classic Mix",
        "desc": "3 processes with staggered arrivals; demonstrates ordering differences between FCFS, SJF, and RR.",
        "processes": [
            {"pid": "P1", "arrival": 0, "burst": 5},
            {"pid": "P2", "arrival": 1, "burst": 3},
            {"pid": "P3", "arrival": 2, "burst": 8},
        ],
        "quantum": 2,
    },
    {
        "name": "Sample 2 – Round Robin Showcase",
        "desc": "4 processes with quantum=3; shows how RR interleaves execution compared to non-preemptive algorithms.",
        "processes": [
            {"pid": "P1", "arrival": 0, "burst": 8},
            {"pid": "P2", "arrival": 1, "burst": 4},
            {"pid": "P3", "arrival": 2, "burst": 9},
            {"pid": "P4", "arrival": 3, "burst": 5},
        ],
        "quantum": 3,
    },
    {
        "name": "Sample 3 – Simultaneous Arrivals",
        "desc": "All processes arrive at time 0; FCFS and SJF differ only in burst-time ordering.",
        "processes": [
            {"pid": "P1", "arrival": 0, "burst": 6},
            {"pid": "P2", "arrival": 0, "burst": 8},
            {"pid": "P3", "arrival": 0, "burst": 7},
            {"pid": "P4", "arrival": 0, "burst": 3},
        ],
        "quantum": 4,
    },
]

# ─── Page Replacement ────────────────────────────────────────────────────────

PAGE_SAMPLES = [
    {
        "name": "Sample 1 – Classic Textbook",
        "desc": "Classic 12-reference string with 3 frames; demonstrates typical FIFO vs LRU fault differences.",
        "frames": 3,
        "pages": [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5],
    },
    {
        "name": "Sample 2 – Belady Region",
        "desc": "Standard Belady anomaly test string; try 3 vs 4 frames with FIFO to observe the anomaly.",
        "frames": 4,
        "pages": [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2],
    },
    {
        "name": "Sample 3 – Locality of Reference",
        "desc": "Working-set pattern showing how LRU exploits temporal locality better than FIFO.",
        "frames": 3,
        "pages": [1, 2, 3, 1, 2, 4, 1, 2, 3, 4],
    },
]

# ─── Disk Scheduling ─────────────────────────────────────────────────────────

DISK_SAMPLES = [
    {
        "name": "Sample 1 – Textbook Example",
        "desc": "Classic example from OS textbooks; head starts at 53 with 8 spread-out requests.",
        "requests": [98, 183, 37, 122, 14, 124, 65, 67],
        "head": 53,
        "direction": "right",
    },
    {
        "name": "Sample 2 – High Traffic",
        "desc": "9 requests spread across a large disk; highlights SSTF greediness vs SCAN fairness.",
        "requests": [55, 58, 39, 18, 90, 160, 150, 38, 184],
        "head": 100,
        "direction": "right",
    },
    {
        "name": "Sample 3 – Symmetric Queue",
        "desc": "Requests symmetrically distributed around the head; head starts at 50.",
        "requests": [20, 40, 60, 80, 100],
        "head": 50,
        "direction": "left",
    },
]
