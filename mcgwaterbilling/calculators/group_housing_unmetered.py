import math
from datetime import date
from ..models.consumer import Consumer
from ..models.result import BillResult
from ..core.sewerage import calculate_sewerage_charge
from ..core.surcharge import calculate_surcharge

def calculate_group_housing_unmetered(consumer: Consumer) -> BillResult:
    """Calculate group housing unmetered water bill."""
    total_days = consumer.total_days
    
    if consumer.is_huda:
        # HUDA Group Housing Policy logic (no yearly 5% increase as per docs)
        area = consumer.plot_size
        
        if area <= 2000.0:
            monthly_cost = 3000.0
        elif area <= 3000.0:
            monthly_cost = 4000.0
        elif area <= 4000.0:
            monthly_cost = 5000.0
        elif area <= 5000.0:
            monthly_cost = 6000.0
        elif area <= 6000.0:
            monthly_cost = 7000.0
        elif area <= 7000.0:
            monthly_cost = 8000.0
        elif area <= 8000.0:
            monthly_cost = 9000.0
        elif area <= 9000.0:
            monthly_cost = 10000.0
        else:
            extra_area = area - 9000.0
            extra_blocks = math.ceil(extra_area / 1000.0)
            monthly_cost = 10000.0 + (extra_blocks * 1000.0)
            
        daily_cost = round((monthly_cost * 12) / 365, 2)
        water_charges = round(daily_cost * total_days, 2)
        sewer_charges = calculate_sewerage_charge(water_charges, is_huda=True)
        wastewater_charges = 0.0
        
        breakdown = {
            "monthly_cost": monthly_cost,
            "daily_cost": round(daily_cost, 4),
            "base_water_charge": water_charges
        }
        
    else:
        # ULB logic: flat rate of ₹96 per month (same as residential)
        monthly_rate = 96.0
        daily_cost = round((monthly_rate * 12) / 365, 2)
        water_charges = round(daily_cost * total_days, 2)
        sewer_charges = calculate_sewerage_charge(water_charges, is_huda=False)
        wastewater_charges = 0.0
        breakdown = {
            "daily_cost": round(daily_cost, 4),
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
