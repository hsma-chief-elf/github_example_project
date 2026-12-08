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

