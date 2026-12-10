"""File reading, report saving, and chart generation helpers."""

import csv
import json
import matplotlib.pyplot as plt
from music_stats import get_top_artists, get_top_genres, time_by_month


def load_csv(filename: str) -> list[dict]:
    """Read a .csv file into song records.

    Returns:
        A list of song dictionaries.
    """
    records: list[dict] = []
    with open(filename, mode="r", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            song = {
                "date": row["date"].strip(),
                "artist": row["artist"].strip(),
                "track": row["track"].strip(),
                "minutes": float(row["minutes"]),
                "genre": row["genre"].strip(),
            }
            records.append(song)
    return records


def load_json(filename: str) -> list[dict]:
    """Read a .json file into song records.

    Returns:
        A list of song dictionaries.
    """
    records: list[dict] = []
    with open(filename, mode="r", encoding="utf-8") as file:
        for item in json.load(file):
            if "msPlayed" in item:
                date_val = item["endTime"][:10]
                artist_val = item["artistName"].strip()
                track_val = item["trackName"].strip()
                minutes_val = round(float(item["msPlayed"]) / 60000.0, 2)
            else:
                date_val = item["date"].strip()
                artist_val = item["artist"].strip()
                track_val = item["track"].strip()
                minutes_val = float(item["minutes"])

            song = {
                "date": date_val,
                "artist": artist_val,
                "track": track_val,
                "minutes": minutes_val,
                "genre": item.get("genre", "Unknown").strip(),
            }
            records.append(song)
    return records


def load_history(filename: str) -> list[dict]:
    """Load listening history from either a .csv or .json file.

    Returns:
        A list of song dictionaries, or an empty list for other extensions.
    """
    if filename.endswith(".csv"):
        return load_csv(filename)
    if filename.endswith(".json"):
        return load_json(filename)
    return []


def save_report(output_path: str, records: list[dict]) -> None:
    """Write a text summary of artists, monthly time, and genres to a file."""
    artists = get_top_artists(records)
    months = time_by_month(records)
    genres = get_top_genres(records)

    with open(output_path, mode="w", encoding="utf-8") as file:
        file.write("Top Artists:\n")
        for artist, mins in artists:
            file.write(f"- {artist}: {mins:.2f} min\n")

        file.write("\nListening Time by Month:\n")
        for month, mins in sorted(months.items()):
            file.write(f"- {month}: {mins:.2f} min\n")

        file.write("\nTop Genres:\n")
        for genre, mins in genres:
            file.write(f"- {genre}: {mins:.2f} min\n")


def save_monthly_chart(output_path: str, records: list[dict]) -> None:
    """Save a bar chart of listening minutes by month to an image file."""
    months_dict = time_by_month(records)
    sorted_months = sorted(months_dict.keys())
    minutes = [months_dict[m] for m in sorted_months]

    fig, ax = plt.subplots()
    ax.bar(sorted_months, minutes)
    ax.set_title("Listening Time by Month")
    ax.set_xlabel("Month")
    ax.set_ylabel("Minutes")
    fig.savefig(output_path)
    plt.close(fig)