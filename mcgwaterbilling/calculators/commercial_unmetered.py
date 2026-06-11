from datetime import date
from ..models.consumer import Consumer
from ..models.result import BillResult
from .residential_unmetered import calculate_residential_unmetered
from ..core.sewerage import calculate_sewerage_charge
from ..core.surcharge import calculate_surcharge

def calculate_commercial_unmetered(consumer: Consumer) -> BillResult:
    """Calculate commercial unmetered water bill (applies to Commercial, Industrial, and Institutional)."""
    total_days = consumer.total_days
    
    if consumer.is_huda:
        # HUDA logic: 150% of Residential Unmetered charges
        # Temporarily create a residential consumer to get base charges
        res_consumer = Consumer(
            consumer_number=consumer.consumer_number,
            category="residential_unmetered",
            start_date=consumer.start_date,
            end_date=consumer.end_date,
            plot_size=consumer.plot_size,
            arrears=0.0,
            payment_on_time=True
        )
        res_result = calculate_residential_unmetered(res_consumer)
        
        base_water_charges = res_result.water_charges
        water_charges = round(base_water_charges * 1.50, 2)
        sewer_charges = calculate_sewerage_charge(water_charges, is_huda=True)
        
        breakdown = {
            "residential_base_water_charges": base_water_charges,
            "commercial_multiplier_applied": 1.50
        }
        # Copy residential breakdowns to provide clear step-by-step audit trail
        for k, v in res_result.breakdown.items():
            breakdown[f"res_{k}"] = v
            
        # Waste water charges (70% of water charges for HUDA unmetered commercial/industrial/institutional)
        wastewater_fee = round(water_charges * 0.70, 2)
        breakdown["wastewater_treatment_fee_calculated"] = wastewater_fee
        
        # We only add it to total_payable if wastewater_applicable is explicitly True
        wastewater_charges = 0.0
        if consumer.wastewater_applicable is True:
            wastewater_charges = wastewater_fee
            
    else:
        # ULB logic: flat rate of ₹1000 per month
        monthly_rate = 1000.0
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
