def prep_game_data(season_data, game_pk):
    game_data = season_data[season_data["game_pk"] == game_pk].copy()
    game_data = game_data[["pitch_name", "release_speed", "pfx_x", "pfx_z", "game_date", "player_name", "pitch_type"]].copy()

    game_data["h_mov"] = game_data["pfx_x"] * 12
    game_data["h_mov"] = -game_data["h_mov"]
    game_data["ivb"] = game_data["pfx_z"] * 12
    game_data["velo"] = game_data["release_speed"]
    game_data["pitch_label"] = game_data["pitch_type"] + " (" + game_data["pitch_name"] + ")"

    return game_data
