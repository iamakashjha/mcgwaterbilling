import math
from datetime import date
from ..models.consumer import Consumer
from ..models.result import BillResult
from ..core.financial_year import split_period_by_financial_year, get_compounding_multiplier
from ..core.sewerage import calculate_sewerage_charge
from ..core.surcharge import calculate_surcharge

def calculate_residential_unmetered(consumer: Consumer) -> BillResult:
    """Calculate residential unmetered water bill."""
    total_days = consumer.total_days
    
    if consumer.is_huda:
        # HUDA Plot size slabs logic
        area = consumer.plot_size
        
        # Determine base rate and additional blocks
        if area <= 50.0:
            base_rate = 50.0
            additional_blocks = 0
            additional_unit_rate = 0.0
        elif area <= 100.0:
            base_rate = 100.0
            additional_blocks = 0
            additional_unit_rate = 0.0
        elif area <= 200.0:
            base_rate = 250.0
            additional_blocks = 0
            additional_unit_rate = 0.0
        else:
            base_rate = 250.0
            extra_area = area - 200.0
            additional_blocks = math.ceil(extra_area / 100.0)
            additional_unit_rate = 200.0
            
        intervals = split_period_by_financial_year(consumer.start_date, consumer.end_date)
        water_charges = 0.0
        breakdown = {}
        
        for fy, days_in_fy, start, end in intervals:
            multiplier = get_compounding_multiplier(fy)
            
            # Compounding the base rate and additional rate per financial year
            compounded_base = round(base_rate * multiplier, 2)
            compounded_additional = round(additional_unit_rate * multiplier, 2)
            
            monthly_cost = compounded_base + (additional_blocks * compounded_additional)
            
            # Convert monthly cost to daily cost: (monthly * 12) / 365
            daily_cost = round((monthly_cost * 12) / 365, 2)
            fy_charge = daily_cost * days_in_fy
            
            fy_label = f"fy_{fy}_{fy+1-2000}"
            breakdown[f"{fy_label}_days"] = float(days_in_fy)
            breakdown[f"{fy_label}_monthly_cost"] = round(monthly_cost, 2)
            breakdown[f"{fy_label}_charge"] = round(fy_charge, 2)
            
            water_charges += fy_charge
            
        water_charges = round(water_charges, 2)
        sewer_charges = calculate_sewerage_charge(water_charges, is_huda=True)
        wastewater_charges = 0.0
        
    else:
        # ULB logic: flat rate of ₹96 per month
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
