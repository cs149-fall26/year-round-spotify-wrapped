"""Pure calculation functions for analyzing music listening history."""


def _get_minutes(pair: tuple[str, float]) -> float:
    """Return the minute total from a (label, minutes) pair.

    Returns:
        The minute total as a float.
    """
    return pair[1]


def get_top_artists(records: list[dict]) -> list[tuple[str, float]]:
    """Rank artists by total listening minutes from highest to lowest.

    Returns:
        A sorted list of (artist, total_minutes) tuples.
    """
    totals: dict[str, float] = {}
    for song in records:
        artist = song["artist"]
        if artist not in totals:
            totals[artist] = 0.0
        totals[artist] += song["minutes"]

    ranked = [(artist, round(mins, 2)) for artist, mins in totals.items()]
    ranked.sort(key=_get_minutes, reverse=True)
    return ranked


def get_top_genres(records: list[dict]) -> list[tuple[str, float]]:
    """Rank genres by total listening minutes from highest to lowest.

    Returns:
        A sorted list of (genre, total_minutes) tuples.
    """
    totals: dict[str, float] = {}
    for song in records:
        genre = song["genre"]
        if genre not in totals:
            totals[genre] = 0.0
        totals[genre] += song["minutes"]

    ranked = [(genre, round(mins, 2)) for genre, mins in totals.items()]
    ranked.sort(key=_get_minutes, reverse=True)
    return ranked


def time_by_month(records: list[dict]) -> dict[str, float]:
    """Sum total listening minutes for each 'YYYY-MM' month.

    Returns:
        A dictionary mapping month strings to total minutes.
    """
    totals: dict[str, float] = {}
    for song in records:
        month = song["date"][:7]
        if month not in totals:
            totals[month] = 0.0
        totals[month] += song["minutes"]

    return {month: round(mins, 2) for month, mins in totals.items()}


def common_artists(user1: list[dict], user2: list[dict]) -> set[str]:
    """Find artist names shared between two users' song lists.

    Returns:
        A set of artist names present in both lists.
    """
    artists1: set[str] = set()
    for song in user1:
        artists1.add(song["artist"])

    artists2: set[str] = set()
    for song in user2:
        artists2.add(song["artist"])

    return artists1 & artists2