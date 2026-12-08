
from django.shortcuts import render
from django.http import Http404
from django.views.decorators.http import require_GET

from .services import search_players, get_player_stats


@require_GET
def player_search(request):
    query = request.GET.get("q", "").strip()
    players = []
    error = None

    if query:
        try:
            players = search_players(query)
        except Exception:
            error = "Unable to retrieve players. Please try again."

    return render(request, "baseball_stats/search.html", {
        "query": query,
        "players": players,
        "error": error,
    })


@require_GET
def player_detail(request, player_id):
    season = request.GET.get("season", "2025")
    group = request.GET.get("group", "hitting")

    if group not in ("hitting", "pitching", "fielding"):
        group = "hitting"

    try:
        stats_data = get_player_stats(
            player_id, season, group
        )
    except Exception:
        stats_data = []

    # MLB API returns stats inside splits
    stats = {}
    if stats_data and stats_data[0].get("splits"):
        stats = stats_data[0]["splits"][0].get("stat", {})

    return render(request, "baseball_stats/player.html", {
        "player_id": player_id,
        "season": season,
        "group": group,
        "stats": stats,
    })
