"""Seek sequence chart using Plotly line+marker chart."""
import plotly.graph_objects as go


def render_seek_chart(sequence, algo_name="", color="#0077FF"):
    """
    Draw a line chart of head position over service steps.
    sequence: list of cylinder positions starting with initial head.
    """
    steps = list(range(len(sequence)))
    labels = [f"Step {i}" for i in steps]
    labels[0] = "Start"

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=steps,
            y=sequence,
            mode="lines+markers+text",
            line=dict(color=color, width=2.5),
            marker=dict(color=color, size=8, line=dict(color="white", width=1.5)),
            text=[str(s) for s in sequence],
            textposition="top center",
            textfont=dict(size=10, color="#1A1D24"),
            hovertemplate="Step %{x}<br>Cylinder: %{y}<extra></extra>",
            name=algo_name,
        )
    )

    fig.update_layout(
        title=dict(text=f"{algo_name} – Seek Sequence", font=dict(size=14, color="#1A1D24"), x=0),
        xaxis=dict(
            title="Service Step",
            tickvals=steps,
            ticktext=labels,
            showgrid=True,
            gridcolor="#E5ECF2",
            tickfont=dict(size=10),
        ),
        yaxis=dict(
            title="Cylinder Position",
            showgrid=True,
            gridcolor="#E5ECF2",
        ),
        height=340,
        plot_bgcolor="#F4F7FB",
        paper_bgcolor="#FFFFFF",
        margin=dict(l=10, r=10, t=50, b=40),
        font=dict(family="Inter, sans-serif"),
    )
    return fig


def render_seek_comparison(results_dict):
    """
    Bar chart comparing total seek distances.
    results_dict: {algo_name: total_seek}
    """
    algos = list(results_dict.keys())
    values = list(results_dict.values())
    colors = ["#0077FF", "#00B7FE", "#F9911E"]

    fig = go.Figure(
        go.Bar(
            x=algos,
            y=values,
            marker_color=colors[: len(algos)],
            text=values,
            textposition="outside",
            textfont=dict(size=13, color="#1A1D24"),
        )
    )
    fig.update_layout(
        title=dict(text="Total Seek Distance Comparison", font=dict(size=14, color="#1A1D24"), x=0),
        yaxis=dict(title="Total Seek Distance", showgrid=True, gridcolor="#E5ECF2"),
        xaxis=dict(title="Algorithm"),
        height=320,
        plot_bgcolor="#F4F7FB",
        paper_bgcolor="#FFFFFF",
        margin=dict(l=10, r=10, t=50, b=40),
        font=dict(family="Inter, sans-serif"),
    )
    return fig
