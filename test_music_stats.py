"""Unit tests for music_stats.py."""

from music_stats import (
    common_artists,
    get_top_artists,
    get_top_genres,
    time_by_month,
)


def test_time_by_month() -> None:
    """Verify time_by_month sums minutes per month and handles empty input."""
    sample_records = [
        {"date": "2026-10-14", "artist": "J. Cole", "minutes": 4.8},
        {"date": "2026-10-20", "artist": "Frank Sinatra", "minutes": 2.4},
        {"date": "2026-11-18", "artist": "Giveon", "minutes": 3.3},
    ]
    assert time_by_month(sample_records) == {"2026-10": 7.2, "2026-11": 3.3}
    assert time_by_month([]) == {}


def test_get_top_artists() -> None:
    """Verify get_top_artists ranks artists from highest to lowest minutes."""
    sample_records = [
        {"date": "2026-10-14", "artist": "J. Cole", "minutes": 4.8, "genre": "Hip-Hop"},
        {"date": "2026-10-20", "artist": "Frank Sinatra", "minutes": 2.4, "genre": "Jazz"},
        {"date": "2026-11-18", "artist": "Giveon", "minutes": 3.3, "genre": "R&B"},
    ]
    assert get_top_artists(sample_records) == [
        ("J. Cole", 4.8),
        ("Giveon", 3.3),
        ("Frank Sinatra", 2.4),
    ]
    assert get_top_artists([]) == []


def test_get_top_genres() -> None:
    """Verify get_top_genres ranks genres from highest to lowest minutes."""
    sample_records = [
        {"date": "2026-10-14", "artist": "J. Cole", "minutes": 4.8, "genre": "Hip-Hop"},
        {"date": "2026-10-20", "artist": "Frank Sinatra", "minutes": 2.4, "genre": "Jazz"},
        {"date": "2026-11-18", "artist": "Giveon", "minutes": 3.3, "genre": "R&B"},
    ]
    assert get_top_genres(sample_records) == [
        ("Hip-Hop", 4.8),
        ("R&B", 3.3),
        ("Jazz", 2.4),
    ]
    assert get_top_genres([]) == []


def test_common_artists() -> None:
    """Verify common_artists returns only shared artist names."""
    user1 = [
        {"date": "2026-10-14", "artist": "J. Cole", "minutes": 4.8},
        {"date": "2026-10-20", "artist": "Frank Sinatra", "minutes": 2.4},
    ]
    user2 = [
        {"date": "2026-11-01", "artist": "J. Cole", "minutes": 3.5},
        {"date": "2026-11-05", "artist": "Kendrick Lamar", "minutes": 2.9},
    ]
    assert common_artists(user1, user2) == {"J. Cole"}
    assert common_artists(user1, []) == set()