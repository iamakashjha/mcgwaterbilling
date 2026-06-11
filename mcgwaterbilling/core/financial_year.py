from datetime import date
from typing import List, Tuple

def get_financial_year(dt: date) -> int:
    """Return the financial year of a given date (e.g., 2025 for 01/12/2025)."""
    return dt.year if dt.month >= 4 else dt.year - 1

def get_compounding_multiplier(fy_year: int) -> float:
    """Compute the 5% compounding rate multiplier since the base year 2022."""
    if fy_year < 2022:
        return 1.0
    return 1.05 ** (fy_year - 2022)

def split_period_by_financial_year(start_date: date, end_date: date) -> List[Tuple[int, int, date, date]]:
    """Split a date range into sub-intervals for each financial year.
    
    Returns a list of (financial_year, days_in_interval, interval_start, interval_end).
    """
    if start_date > end_date:
        raise ValueError("start_date cannot be after end_date")
        
    intervals = []
    min_year = start_date.year - 1
    max_year = end_date.year + 1
    
    for y in range(min_year, max_year + 1):
        fy_start = date(y, 4, 1)
        fy_end = date(y + 1, 3, 31)
        
        intersect_start = max(start_date, fy_start)
        intersect_end = min(end_date, fy_end)
        
        if intersect_start <= intersect_end:
            days = (intersect_end - intersect_start).days + 1
            intervals.append((y, days, intersect_start, intersect_end))
            
    return sorted(intervals, key=lambda x: x[0])
