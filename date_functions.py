from datetime import date

def calculate_days_until_christmas() -> int:
    """Calculate days from current date until the next Christmas

    Returns:
        Number of days until Christmas
    """
    today = date.today()
    christmas = date(today.year, 12, 25)

    # Increment year of Christmas by 1 if Christmas has passed this year
    if christmas < today:
        christmas = date(today.year + 1, 12, 25)

    return (christmas-today).days

def return_day_of_week(input_date:date) -> str:
    """Calculates the day of the week for a given date and returns a message
    confirming the date and the name of the weekday

    Args:
        input_date: The given date in date format

    Returns:
        String representing the date with the day name
    """
    name_of_day = input_date.strftime("%A")
    return (f"{input_date} is a {name_of_day}")

