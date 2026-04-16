import streamlit as st
import pandas as pd
from pybaseball import statcast_pitcher
from data_functions import prep_game_data
from player_search import find_players_exact
from plot_pitch import make_pitch_plot

CURRENT_SEASON = 2026
STATCAST_CACHE_TTL_SECONDS = 3600

@st.cache_data(ttl=STATCAST_CACHE_TTL_SECONDS)
def get_season_data(start_date, end_date, player_id):
    data = statcast_pitcher(start_date, end_date, player_id)
    data = data[data["game_type"] == "R"].copy()
    return data

def format_game_label(game):
    date = pd.to_datetime(game["game_date"])
    opponent = game["away_team"] if game["inning_topbot"] == "Top" else game["home_team"]
    return f"{date.month}-{date.day}-{date.year} (vs {opponent})"

st.set_page_config(layout="wide")

if "fig" not in st.session_state:
    st.session_state.fig = None
if "loaded_season_key" not in st.session_state:
    st.session_state.loaded_season_key = None
if "season_data" not in st.session_state:
    st.session_state.season_data = None
if "games" not in st.session_state:
    st.session_state.games = None

st.title("PitchViz 3D")

left_col, center_col = st.columns([1, 3])

with left_col:
    st.subheader("Build Plot")

    name = st.text_input("Enter pitcher name (First Last)")

    if name:
        parts = name.strip().split()

        if len(parts) < 2:
            st.write("Enter first and last name.")
        else:
            players = find_players_exact(name)

            if len(players) == 0:
                st.write("No players found.")
            else:
                if len(players) == 1:
                    selected_player = players.iloc[0]
                else:
                    selected_label = st.selectbox("Select player", players["label"].tolist())
                    selected_player = players.loc[players["label"] == selected_label].iloc[0]

                first_year = int(selected_player["mlb_played_first"])
                last_year = int(selected_player["mlb_played_last"])
                season_last_year = CURRENT_SEASON if last_year >= CURRENT_SEASON - 1 else last_year

                season = st.selectbox("Select season", list(range(first_year, season_last_year + 1)), index=(season_last_year - first_year))
                season_key = f"{int(selected_player['key_mlbam'])}-{season}"

                if st.button("Load Games", width="stretch"):
                    start_date = f"{season}-03-01"
                    end_date = f"{season}-11-30"

                    with st.spinner("Loading games..."):
                        season_data = get_season_data(start_date, end_date, selected_player["key_mlbam"])

                    st.session_state.loaded_season_key = season_key
                    st.session_state.season_data = season_data
                    st.session_state.games = season_data[["game_pk", "game_date", "home_team", "away_team", "inning_topbot"]].drop_duplicates("game_pk").sort_values("game_date").reset_index(drop=True) if len(season_data) > 0 else pd.DataFrame()

                if st.session_state.loaded_season_key == season_key:
                    season_data = st.session_state.season_data
                    games = st.session_state.games

                    if len(games) > 0:
                        games["label"] = games.apply(format_game_label, axis=1)
                        game_label = st.selectbox("Select game", games["label"].tolist())
                        selected_game = games.loc[games["label"] == game_label].iloc[0]

                        if st.button("Build Plot", width="stretch"):
                            game_data = prep_game_data(season_data, selected_game["game_pk"])

                            st.session_state.fig = make_pitch_plot(game_data, selected_player, season, selected_game)
                    else:
                        st.write("No games found.")

with center_col:
    if st.session_state.fig is not None:
        st.plotly_chart(st.session_state.fig, width="stretch", theme=None)
    else:
        st.write("Build a plot to display it here.")
