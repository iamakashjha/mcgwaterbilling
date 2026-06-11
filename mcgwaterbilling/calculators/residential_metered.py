import calendar
from datetime import date, timedelta
from typing import List, Tuple
from ..models.consumer import Consumer
from ..models.result import BillResult
from ..core.financial_year import get_financial_year, get_compounding_multiplier
from ..core.proration import get_month_proration_factor
from ..core.slab_engine import calculate_slab_charges
from ..core.sewerage import calculate_sewerage_charge
from ..core.surcharge import calculate_surcharge

def split_by_calendar_month(start_date: date, end_date: date) -> List[Tuple[date, date, int, int]]:
    """Split billing period into calendar month intervals.
    
    Returns a list of (interval_start, interval_end, days_billed, total_days_in_month).
    """
    intervals = []
    curr = start_date
    while curr <= end_date:
        year = curr.year
        month = curr.month
        total_days_in_month = calendar.monthrange(year, month)[1]
        month_end = date(year, month, total_days_in_month)
        
        actual_end = min(end_date, month_end)
        days_billed = (actual_end - curr).days + 1
        
        intervals.append((curr, actual_end, days_billed, total_days_in_month))
        curr = actual_end + timedelta(days=1)
        
    return intervals

def calculate_residential_metered(consumer: Consumer) -> BillResult:
    """Calculate residential metered water bill."""
    total_days = consumer.total_days
    consumption = consumer.consumption
    
    if consumer.is_huda:
        # HUDA progressive slab logic
        per_day = consumption / total_days if total_days > 0 else 0.0
        intervals = split_by_calendar_month(consumer.start_date, consumer.end_date)
        
        water_charges = 0.0
        breakdown = {}
        
        # Base slab definition: [(width, base_rate)]
        base_slabs = [
            (10.0, 2.50),
            (10.0, 5.00),
            (10.0, 8.00),
            (float('inf'), 10.00)
        ]
        
        for idx, (start, end, days_billed, total_month_days) in enumerate(intervals):
            month_consumption = round(days_billed * per_day, 2)
            fy = get_financial_year(start)
            multiplier = get_compounding_multiplier(fy)
            
            # Compound the base slab rates for this financial year
            compounded_slabs = [(width, round(rate * multiplier, 2)) for width, rate in base_slabs]
            
            # Get proration factor for the month
            factor = get_month_proration_factor(days_billed, total_month_days)
            
            # Calculate charges for this month
            month_charge, month_breakdown = calculate_slab_charges(month_consumption, compounded_slabs, factor)
            water_charges += month_charge
            
            # Add to breakdown for details
            month_label = f"month_{start.strftime('%Y_%m')}"
            for slab_key, charge in month_breakdown.items():
                breakdown[f"{month_label}_{slab_key}"] = charge
                
        water_charges = round(water_charges, 2)
        sewer_charges = calculate_sewerage_charge(water_charges, is_huda=True)
        wastewater_charges = 0.0
        
    else:
        # ULB logic: flat rate per KL (₹1.00)
        water_charges = round(consumption * 1.00, 2)
        sewer_charges = calculate_sewerage_charge(water_charges, is_huda=False)
        wastewater_charges = 0.0
        breakdown = {
            "flat_rate_water_charge": water_charges
        }
        
    surcharge = calculate_surcharge(water_charges, sewer_charges, consumer.payment_on_time)
    
    total_payable = round(water_charges + sewer_charges + wastewater_charges + surcharge + consumer.arrears, 2)
    
    return BillResult(
        consumer_number=consumer.consumer_number,
        category=consumer.category,
        start_date=consumer.start_date,
        end_date=consumer.end_date,
        total_days=total_days,
        water_charges=water_charges,
        sewer_charges=sewer_charges,
        wastewater_charges=wastewater_charges,
        surcharge=surcharge,
        arrears=consumer.arrears,
        total_payable=total_payable,
        breakdown=breakdown
    )
