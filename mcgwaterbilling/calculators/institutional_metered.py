from datetime import date
from ..models.consumer import Consumer
from ..models.result import BillResult
from ..core.financial_year import split_period_by_financial_year, get_compounding_multiplier
from ..core.sewerage import calculate_sewerage_charge
from ..core.surcharge import calculate_surcharge

def calculate_institutional_metered(consumer: Consumer) -> BillResult:
    """Calculate institutional metered water bill."""
    total_days = consumer.total_days
    consumption = consumer.consumption
    
    if consumer.is_huda:
        # HUDA logic: base rate is ₹10.00 per KL, compounded annually
        per_day = consumption / total_days if total_days > 0 else 0.0
        intervals = split_period_by_financial_year(consumer.start_date, consumer.end_date)
        
        water_charges = 0.0
        breakdown = {}
        
        for fy, days_in_fy, start, end in intervals:
            multiplier = get_compounding_multiplier(fy)
            compounded_rate = round(10.00 * multiplier, 2)
            
            fy_consumption = round(days_in_fy * per_day, 2)
            fy_charge = round(fy_consumption * compounded_rate, 2)
            
            fy_label = f"fy_{fy}_{fy+1-2000}"
            breakdown[f"{fy_label}_days"] = float(days_in_fy)
            breakdown[f"{fy_label}_rate"] = compounded_rate
            breakdown[f"{fy_label}_consumption"] = round(fy_consumption, 4)
            breakdown[f"{fy_label}_charge"] = round(fy_charge, 2)
            
            water_charges += fy_charge
            
        water_charges = round(water_charges, 2)
        sewer_charges = calculate_sewerage_charge(water_charges, is_huda=True)
        wastewater_charges = 0.0
        
    else:
        # ULB logic: flat rate of ₹4.00 per KL
        water_charges = round(consumption * 4.00, 2)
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
