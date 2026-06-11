import calendar
from datetime import date

def get_days_in_calendar_month(year: int, month: int) -> int:
    """Return the total number of days in the specified calendar month."""
    return calendar.monthrange(year, month)[1]

def get_month_proration_factor(days_billed: int, total_days_in_month: int) -> float:
    """Compute the proration factor for a month.
    
    If the consumer was billed for the entire calendar month, the factor is 1.0.
    Otherwise, the factor is days_billed / 30.0.
    """
    if days_billed <= 0:
        return 0.0
    if days_billed >= total_days_in_month:
        return 1.0
    return days_billed / 30.0
