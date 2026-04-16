from pybaseball import playerid_lookup

def add_player_labels(players):
    players["label"] = players["name_first"] + " " + players["name_last"] + " (" + players["mlb_played_first"].astype(str) + "-" + players["mlb_played_last"].astype(str) + ")"
    return players

def find_players_exact(name):
    parts = name.strip().split()

    if len(parts) < 2:
        return None

    first = parts[0]
    last = parts[-1]

    players = playerid_lookup(last, first).copy()

    if len(players) == 0:
        return players

    return add_player_labels(players.reset_index(drop=True))
