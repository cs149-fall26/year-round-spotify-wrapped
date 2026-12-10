# Year-Round Spotify Wrapped

Kyle Helm, CS 149, Fall 2026

## What This Program Does

Spotify Wrapped only comes out once a year, so this program lets me track my listening habits year-round and see what music I have in common with my friends. It reads a listening history file and provides an interactive menu to view top artists, monthly listening time, top genres, shared artists with a friend, a saved text report, and a monthly bar chart.

## Data

The program uses `listening_history.csv` (and `friend_history.csv` for friend comparisons), which are hand-typed sample files for testing, as well as Spotify's exported `StreamingHistory_music_0.json` file. Each song play is stored in a list of dictionaries (`list[dict]`) with the date, artist, track name, minutes played, and genre:

```json
[
  {
    "date": "2026-10-14",
    "artist": "J. Cole",
    "track": "No Role Modelz",
    "minutes": 4.8,
    "genre": "Hip-Hop"
  }
]

Minimum Version
The minimum working version includes:

Loading song records from a .csv or .json file (load_csv(), load_json(), and load_history() in file_io.py)

Calculating and ranking top artists and top genres by total minutes (get_top_artists() and get_top_genres() in music_stats.py)

Grouping total listening minutes by "YYYY-MM" month (time_by_month() in music_stats.py)

Finding shared artists between two listening history files using set intersection (common_artists() in music_stats.py)

Saving a formatted listening summary to summary.txt (save_report() in file_io.py)

An interactive command-line menu loop (main.py) and passing pytest unit tests (test_music_stats.py)

Stretch Goals
S61 (Data Visualization): save_monthly_chart() in file_io.py draws and saves a bar chart of monthly listening minutes to monthly_chart.png using matplotlib (listed in requirements.txt).

How to Run It
Install dependencies: pip install -r requirements.txt

Start the program: python main.py

Run unit tests: pytest

Check style: ruff check

Claims
Basic

B1. The README.md states what the program does, the data it uses, how to run it, and what claims it satisfies.

B2. Every feature the README lists works.

B3. The whole project passes ruff check with no violations, including docstrings on every module and function.

B4. The program is organized into functions that take parameters and return results.

B5. Uses an if statement (load_history(), load_json(), and handle_choice()).

B6. Uses a while loop that does real work (the interactive menu loop in main.py).

B7. Reads data from a file (load_csv()/load_json()) and writes data to a file (save_report() and save_monthly_chart()).

B8. Produces output for the user, formatted for reading rather than as raw Python values.

B9. Uses a dictionary (get_top_artists(), get_top_genres(), time_by_month()) and a set (common_artists()) for a good reason.

B10. Has passing pytest tests in test_music_stats.py.

B11. The project lives in a git repository with commits spread over the project, not all made at the end.

B12. Uses nested data (list[dict] of song records).

Intermediate

I13. Converts input to the type it needs with float().

I15. Uses f-strings with format specifiers (:.2f) to round minutes.

I22. The program is split into modules (music_stats.py, file_io.py, and main.py) that import from each other.

I23. Builds a bigger job out of smaller functions (load_history() calls load_csv()/load_json(), save_report() calls get_top_artists(), time_by_month(), and get_top_genres(), and save_monthly_chart() calls time_by_month()).

I25. Uses tuples (str, float) to pair each artist or genre with its total minutes.

I26. Passes data between functions through parameters and return values, with no global variables.

I27. Uses if __name__ == "__main__": in main.py.

I28. Functions have type hints on parameters and return values.

I29. Uses for loops to accumulate totals (get_top_artists(), get_top_genres(), time_by_month()).

I35. Changes lists in place with .append() and .sort().

I37. Slices strings (song["date"][:7] and item["endTime"][:10]).

I38. Cleans and formats text with .strip() and ", ".join().

I39. Uses .get() with a default (item.get("genre", "Unknown")) and checks keys before using them (if artist not in totals:).

I40. Iterates over .items() (totals.items() and sorted(months.items())).

I42. Uses a list comprehension ([months_dict[m] for m in sorted_months] in save_monthly_chart()).

I43. Uses a dictionary comprehension ({month: round(mins, 2) for month, mins in totals.items()} in time_by_month()).

I44. Loads data from a JSON file with json.load().

I45. Loads data from a CSV file with csv.DictReader().

I51. Tests check edge cases ([]) as well as ordinary inputs.

I52. Tests use small sample data typed directly into the test.

I53. test_music_stats.py achieves 100% test coverage of the pure logic module music_stats.py.

I54. Uses .sort(key=_get_minutes, reverse=True).

Stretch

S61. save_monthly_chart() in file_io.py draws and saves a bar chart of monthly listening minutes using matplotlib (listed in requirements.txt).