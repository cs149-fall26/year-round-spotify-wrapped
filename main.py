"""Menu program for viewing music listening stats."""

from file_io import load_history, save_monthly_chart, save_report
from music_stats import (
    common_artists,
    get_top_artists,
    get_top_genres,
    time_by_month,
)


def handle_choice(choice: str, records: list[dict]) -> None:
    """Run the selected menu action on the loaded listening records."""
    if choice == "1":
        for artist, mins in get_top_artists(records):
            print(f"{artist}: {mins:.2f} min")
    elif choice == "2":
        months = time_by_month(records)
        for month, mins in sorted(months.items()):
            print(f"{month}: {mins:.2f} min")
    elif choice == "3":
        for genre, mins in get_top_genres(records):
            print(f"{genre}: {mins:.2f} min")
    elif choice == "4":
        friend_file = input("Enter friend's file (.csv or .json): ").strip()
        friend_records = load_history(friend_file)
        shared = common_artists(records, friend_records)
        print("Shared artists:", ", ".join(sorted(shared)))
    elif choice == "5":
        save_report("summary.txt", records)
        print("Saved summary to summary.txt!")
    elif choice == "6":
        save_monthly_chart("monthly_chart.png", records)
        print("Saved chart to monthly_chart.png!")


def main() -> None:
    """Ask the user for a file and display listening stats."""
    filename = input("Enter your history file (.csv or .json): ").strip()
    records = load_history(filename)

    choice = ""
    while choice != "7":
        print(
            "\n1. Top Artists  2. Monthly Time  3. Top Genres  "
            "4. Compare Friend  5. Save Report  6. Save Chart  7. Quit"
        )
        choice = input("Choose 1-7: ").strip()
        handle_choice(choice, records)


if __name__ == "__main__":
    main()