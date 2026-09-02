"""
CPU Scheduling Algorithms: FCFS, SJF (Non-preemptive), Round Robin
Each function returns (gantt_blocks, results_df)
  gantt_blocks: list of {pid, start, end}
  results_df:   DataFrame with Process, Arrival, Burst, Finish, Waiting Time, Turnaround Time
"""
import pandas as pd


def fcfs(processes):
    """First Come First Served scheduling (non-preemptive)."""
    procs = sorted(processes, key=lambda x: (x["arrival"], x["pid"]))
    current_time = 0
    gantt_blocks = []
    results = []

    for p in procs:
        if current_time < p["arrival"]:
            current_time = p["arrival"]
        start = current_time
        end = current_time + p["burst"]
        gantt_blocks.append({"pid": p["pid"], "start": start, "end": end})
        wt = start - p["arrival"]
        tat = end - p["arrival"]
        results.append(
            {
                "Process": p["pid"],
                "Arrival": p["arrival"],
                "Burst": p["burst"],
                "Start": start,
                "Finish": end,
                "Waiting Time": wt,
                "Turnaround Time": tat,
            }
        )
        current_time = end

    df = pd.DataFrame(results)
    return gantt_blocks, df


def sjf(processes):
    """Shortest Job First scheduling (Non-preemptive)."""
    remaining = [p.copy() for p in processes]
    current_time = 0
    gantt_blocks = []
    results = []

    while remaining:
        arrived = [p for p in remaining if p["arrival"] <= current_time]
        if not arrived:
            current_time = min(p["arrival"] for p in remaining)
            arrived = [p for p in remaining if p["arrival"] <= current_time]

        # Tie-break: shortest burst, then earliest arrival, then pid
        p = min(arrived, key=lambda x: (x["burst"], x["arrival"], x["pid"]))
        remaining.remove(p)

        start = current_time
        end = current_time + p["burst"]
        gantt_blocks.append({"pid": p["pid"], "start": start, "end": end})
        wt = start - p["arrival"]
        tat = end - p["arrival"]
        results.append(
            {
                "Process": p["pid"],
                "Arrival": p["arrival"],
                "Burst": p["burst"],
                "Start": start,
                "Finish": end,
                "Waiting Time": wt,
                "Turnaround Time": tat,
            }
        )
        current_time = end

    df = pd.DataFrame(results)
    return gantt_blocks, df


def round_robin(processes, quantum):
    """Round Robin scheduling with given time quantum."""
    if quantum <= 0:
        quantum = 1
    proc_list = sorted(processes, key=lambda x: (x["arrival"], x["pid"]))
    n = len(proc_list)

    remaining_burst = {p["pid"]: p["burst"] for p in proc_list}
    arrival_map = {p["pid"]: p["arrival"] for p in proc_list}
    burst_orig = {p["pid"]: p["burst"] for p in proc_list}

    gantt_blocks = []
    finish_time = {}
    ready_queue = []
    current_time = 0
    proc_idx = 0
    in_queue = set()

    # Seed initial arrivals at time 0
    while proc_idx < n and proc_list[proc_idx]["arrival"] <= current_time:
        pid = proc_list[proc_idx]["pid"]
        ready_queue.append(pid)
        in_queue.add(pid)
        proc_idx += 1

    while ready_queue or proc_idx < n:
        if not ready_queue:
            current_time = proc_list[proc_idx]["arrival"]
            while proc_idx < n and proc_list[proc_idx]["arrival"] <= current_time:
                pid = proc_list[proc_idx]["pid"]
                ready_queue.append(pid)
                in_queue.add(pid)
                proc_idx += 1

        pid = ready_queue.pop(0)
        exec_time = min(quantum, remaining_burst[pid])

        gantt_blocks.append({"pid": pid, "start": current_time, "end": current_time + exec_time})
        current_time += exec_time
        remaining_burst[pid] -= exec_time

        # Admit newly arrived processes (arrived during this slice)
        while proc_idx < n and proc_list[proc_idx]["arrival"] <= current_time:
            npid = proc_list[proc_idx]["pid"]
            if npid not in in_queue:
                ready_queue.append(npid)
                in_queue.add(npid)
            proc_idx += 1

        if remaining_burst[pid] > 0:
            ready_queue.append(pid)
        else:
            finish_time[pid] = current_time

    results = []
    for p in proc_list:
        pid = p["pid"]
        ft = finish_time.get(pid, current_time)
        arr = arrival_map[pid]
        burst = burst_orig[pid]
        tat = ft - arr
        wt = max(0, tat - burst)
        results.append(
            {
                "Process": pid,
                "Arrival": arr,
                "Burst": burst,
                "Finish": ft,
                "Waiting Time": wt,
                "Turnaround Time": tat,
            }
        )

    return gantt_blocks, pd.DataFrame(results)


def get_averages(df):
    """Return average Waiting Time and Turnaround Time from a results DataFrame."""
    return {
        "avg_wt": round(df["Waiting Time"].mean(), 2),
        "avg_tat": round(df["Turnaround Time"].mean(), 2),
    }
