
import requests

BASE_URL = "https://statsapi.mlb.com/api/v1"


def search_players(name):
    """Search MLB players by name."""
    url = f"{BASE_URL}/people/search"

    response = requests.get(
        url,
        params={"names": name},
        timeout=10,
    )

    response.raise_for_status()
    return response.json().get("people", [])


def get_player_stats(player_id, season, group="hitting"):
    """Get a player's seasonal stats."""
    url = f"{BASE_URL}/people/{player_id}/stats"

    params = {
        "stats": "season",
        "group": group,
        "season": season,
    }

    response = requests.get(
        url,
        params=params,
        timeout=10,
    )

    response.raise_for_status()
    return response.json().get("stats", [])
