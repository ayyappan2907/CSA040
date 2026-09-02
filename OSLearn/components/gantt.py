"""Gantt chart renderer using Plotly horizontal bars."""
import plotly.graph_objects as go

PROCESS_COLORS = [
    "#0077FF", "#00B7FE", "#F9911E", "#7B61FF", "#00C48C",
    "#EF476F", "#FFD166", "#06D6A0", "#118AB2", "#E63946",
]


def render_gantt(gantt_blocks, title="Gantt Chart"):
    """
    Render a horizontal Gantt / timeline chart.
    gantt_blocks: list of {pid, start, end}
    """
    if not gantt_blocks:
        return None

    # Assign stable colors per unique process id
    pids = list(dict.fromkeys(b["pid"] for b in gantt_blocks))
    color_map = {pid: PROCESS_COLORS[i % len(PROCESS_COLORS)] for i, pid in enumerate(pids)}

    fig = go.Figure()
    added_legend = set()

    for block in gantt_blocks:
        pid = block["pid"]
        show_legend = pid not in added_legend
        added_legend.add(pid)
        width = block["end"] - block["start"]

        fig.add_trace(
            go.Bar(
                x=[width],
                y=["CPU"],
                base=block["start"],
                orientation="h",
                name=pid,
                marker_color=color_map[pid],
                marker_line=dict(color="white", width=2),
                text=pid if width > 0.5 else "",
                textposition="inside",
                insidetextanchor="middle",
                showlegend=show_legend,
                legendgroup=pid,
                hovertemplate=(
                    f"<b>{pid}</b><br>Start: {block['start']}<br>"
                    f"End: {block['end']}<br>Duration: {width}<extra></extra>"
                ),
            )
        )

    # Collect all time boundaries for tick marks
    times = sorted(
        set([b["start"] for b in gantt_blocks] + [b["end"] for b in gantt_blocks])
    )

    fig.update_layout(
        title=dict(text=title, font=dict(size=15, color="#1A1D24"), x=0),
        barmode="stack",
        xaxis=dict(
            title="Time Units",
            tickvals=times,
            ticktext=[str(t) for t in times],
            showgrid=True,
            gridcolor="#E5ECF2",
            zeroline=False,
            tickfont=dict(size=11, color="#1A1D24"),
        ),
        yaxis=dict(
            showticklabels=False,
            showgrid=False,
        ),
        height=170,
        plot_bgcolor="#F4F7FB",
        paper_bgcolor="#FFFFFF",
        margin=dict(l=10, r=10, t=45, b=40),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.05,
            xanchor="right",
            x=1,
            font=dict(size=11),
        ),
        font=dict(family="Inter, sans-serif"),
    )
    return fig
