"""
Page-replacement frame-state table renderer.
Returns an HTML string to be displayed via st.markdown(..., unsafe_allow_html=True).
"""


def render_frame_table(pages, steps, faults, num_frames, algo_name=""):
    """
    Build an HTML table:
      - Columns = each page reference (step)
      - Rows    = Frame 0 … Frame (num_frames-1)  +  Fault/Hit row
      - Fault columns: orange header; Hit columns: light-blue tint header
    """
    n = len(pages)

    # ---------- header row (page references) ----------
    header_cells = "<th style='background:#EAF3FF;color:#1A1D24;padding:6px 10px;border:1px solid #E5ECF2;min-width:40px;'>Frame</th>"
    for i, page in enumerate(pages):
        if faults[i]:
            bg = "#F9911E"
            color = "white"
        else:
            bg = "#EAF3FF"
            color = "#1A1D24"
        header_cells += (
            f"<th style='background:{bg};color:{color};padding:6px 10px;"
            f"border:1px solid #E5ECF2;min-width:40px;'>{page}</th>"
        )

    # ---------- frame rows ----------
    frame_rows = ""
    for frame_idx in range(num_frames):
        row = f"<td style='background:#EAF3FF;color:#1A1D24;font-weight:600;padding:6px 10px;border:1px solid #E5ECF2;'>F{frame_idx}</td>"
        for step_idx in range(n):
            val = steps[step_idx][frame_idx]
            cell_val = str(val) if val is not None else ""
            if faults[step_idx] and val == pages[step_idx]:
                # Newly loaded page on fault
                cell_style = "background:#FFF3E0;color:#E65100;font-weight:700;border:2px solid #F9911E;"
            else:
                cell_style = "background:#FFFFFF;color:#1A1D24;"
            row += f"<td style='{cell_style}padding:6px 10px;border:1px solid #E5ECF2;text-align:center;'>{cell_val}</td>"
        frame_rows += f"<tr>{row}</tr>"

    # ---------- fault / hit indicator row ----------
    fault_row = "<td style='background:#EAF3FF;color:#1A1D24;font-weight:600;padding:6px 10px;border:1px solid #E5ECF2;'>Status</td>"
    for f in faults:
        if f:
            fault_row += (
                "<td style='background:#F9911E;color:white;font-weight:700;"
                "padding:6px 10px;border:1px solid #E5ECF2;text-align:center;'>FAULT</td>"
            )
        else:
            fault_row += (
                "<td style='background:#EAF3FF;color:#0077FF;font-weight:600;"
                "padding:6px 10px;border:1px solid #E5ECF2;text-align:center;'>HIT</td>"
            )

    html = f"""
    <div style='overflow-x:auto;margin-top:12px;'>
    <table style='border-collapse:collapse;font-size:13px;font-family:Inter,sans-serif;width:100%;'>
      <thead><tr>{header_cells}</tr></thead>
      <tbody>
        {frame_rows}
        <tr>{fault_row}</tr>
      </tbody>
    </table>
    </div>
    """
    return html
