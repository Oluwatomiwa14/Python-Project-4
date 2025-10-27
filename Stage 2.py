import calendar
from datetime import datetime


def print_year_calendar():
    """Generates and prints a calendar for a user-specified year."""
    try:
        # Get the year from user input.
        year = int(input("Enter a year: "))
    except ValueError:
        print("Invalid input. Please enter a valid year (e.g., 2023).")
        return

    # Loop through all 12 months.
    for month in range(1, 13):
        print(f"\n{calendar.month_name[month]}")
        print("Mon Tue Wed Thu Fri Sat Sun")

        # Get the number of days in the current month and the starting weekday.
        # weekday() returns 0 for Monday, 6 for Sunday.
        days_in_month = calendar.monthrange(year, month)[1]
        weekday = datetime(year, month, 1).weekday()

        # Print filler characters for the days before the first day of the month.
        for _ in range(weekday):
            print("--", end='  ')

        # Print the days of the month.
        for day in range(1, days_in_month + 1):
            # Print day with leading 0 if it's a single-digit number.
            print(f" {day:02} ", end='')
            weekday = (weekday + 1) % 7

            # Start a new line after Sunday (when weekday becomes 0).
            if weekday == 0:
                print()

        # Add a final newline to separate months cleanly.
        print()


if __name__ == "__main__":
    print_year_calendar()

