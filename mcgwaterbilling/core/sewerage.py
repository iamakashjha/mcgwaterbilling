def calculate_sewerage_charge(water_charges: float, is_huda: bool) -> float:
    """Calculate sewerage charges.
    
    HUDA: 20% of total water charges.
    ULB: 25% of total water charges.
    """
    rate = 0.20 if is_huda else 0.25
    return round(water_charges * rate, 2)
