import numpy as np
import plotly.express as px
import plotly.graph_objects as go

def make_pitch_plot(game_data, selected_player, season, selected_game):

    pitch_colors = {
        "FF": "#D22D49", "FT": "#DE6A04", "SI": "#FE9D00", "FC": "#933F2C",
        "CH": "#1DBE3A", "FS": "#3BACAC", "SC": "#60DB33", "FO": "#55CCAB",
        "ST": "#DDB33A", "SL": "#EEE716", "GY": "#FFFF99", "SV": "#93AFD4",
        "CU": "#00D1ED", "KC": "#6236CD", "KN": "#3C44CD", "CS": "#0068FF"
    }

    pitcher_display = selected_player["name_first"] + " " + selected_player["name_last"]
    season_display = str(season)
    game_date_display = str(selected_game["game_date"])
    pitch_count_display = len(game_data)

    velo_min = game_data["velo"].min()
    velo_max = game_data["velo"].max()
    x_min = int(np.floor(velo_min - 5))
    x_max = int(np.ceil(velo_max + 5))

    tick_start = int(5 * np.floor(x_min / 5))
    tick_end = int(5 * np.ceil(x_max / 5))
    velo_ticks = list(range(tick_start, tick_end + 1, 5))
    max_break = max(game_data["h_mov"].abs().max(), game_data["ivb"].abs().max())
    movement_limit = max(25, int(5 * np.ceil(max_break / 5)))
    movement_ticks = list(range(-movement_limit, movement_limit + 1, 5))
    movement_label_ticks = list(range(-movement_limit, movement_limit + 1, 10))

    fig = px.scatter_3d(game_data, x="velo", y="h_mov", z="ivb", color="pitch_type", color_discrete_map=pitch_colors)

    for trace in fig.data:
        code = trace.name
        full = game_data.loc[game_data["pitch_type"] == code, "pitch_name"].iloc[0]
        trace.name = f"{code} ({full})"
        trace.legendgroup = trace.name

    # plane at 90 mph
    y = np.linspace(-movement_limit, movement_limit, 20)
    z = np.linspace(-movement_limit, movement_limit, 20)
    Y, Z = np.meshgrid(y, z)
    X = np.full_like(Y, 90)

    fig.add_surface(x=X, y=Y, z=Z, showscale=False, opacity=0.15, colorscale=[[0, "lightgray"], [1, "lightgray"]], hoverinfo="skip")

    # grid lines on plane
    for v in movement_ticks:
        fig.add_trace(go.Scatter3d(x=[90, 90], y=[v, v], z=[-movement_limit, movement_limit], mode="lines", line=dict(color="gray", width=1), showlegend=False, hoverinfo="skip"))
        fig.add_trace(go.Scatter3d(x=[90, 90], y=[-movement_limit, movement_limit], z=[v, v], mode="lines", line=dict(color="gray", width=1), showlegend=False, hoverinfo="skip"))

    # tick labels on plane
    for v in movement_label_ticks:
        fig.add_trace(go.Scatter3d(x=[90.2], y=[v], z=[-movement_limit + 0.1], mode="text", text=[str(v)], showlegend=False, hoverinfo="skip"))
        if v != -movement_limit:
            fig.add_trace(go.Scatter3d(x=[90.2], y=[-movement_limit + 0.1], z=[v], mode="text", text=[str(v)], showlegend=False, hoverinfo="skip"))

    # custom velocity axis along bottom
    fig.add_trace(go.Scatter3d(x=[x_max, x_min], y=[0, 0], z=[-movement_limit, -movement_limit], mode="lines", line=dict(color="gray", width=2), showlegend=False, hoverinfo="skip"))

    for v in velo_ticks:
        fig.add_trace(go.Scatter3d(x=[v], y=[0], z=[-movement_limit + 1], mode="text", text=[str(v)], showlegend=False, hoverinfo="skip"))

    # selection info in same column as legend
    fig.add_trace(go.Scatter3d(x=[None], y=[None], z=[None], mode="markers", marker=dict(size=0, opacity=0), showlegend=True, name=" "))

    fig.add_trace(go.Scatter3d(x=[None], y=[None], z=[None], mode="markers", marker=dict(size=0, opacity=0), showlegend=True, name="Selection"))

    for line in [f"Pitcher: {pitcher_display}", f"Season: {season_display}", f"Game: {game_date_display}", f"Pitches: {pitch_count_display}"]:
        fig.add_trace(go.Scatter3d(x=[None], y=[None], z=[None], mode="markers", marker=dict(size=0, opacity=0), showlegend=True, name=line))

    fig.update_layout(
        width=1200, height=780, paper_bgcolor="white",
        margin=dict(l=20, r=20, t=20, b=20), font=dict(color="black"),
        scene=dict(
            domain=dict(x=[0.22, 0.68], y=[0.06, 0.96]),
            xaxis=dict(title="", range=[x_max, x_min], showbackground=False, showgrid=False, showticklabels=False, zeroline=False),
            yaxis=dict(title="", range=[-movement_limit, movement_limit], showbackground=False, showgrid=False, showticklabels=False, zeroline=False),
            zaxis=dict(title="", range=[-movement_limit, movement_limit], showbackground=False, showgrid=False, showticklabels=False, zeroline=False),
            aspectmode="cube", camera=dict(eye=dict(x=2.0, y=2.0, z=1.2)), bgcolor="rgba(0,0,0,0)"
        ),
        legend=dict(title="Pitch Type", x=0.71, y=0.92, xanchor="left", yanchor="top", bgcolor="rgba(0,0,0,0)", font=dict(size=12), itemsizing="constant")
    )

    return fig
