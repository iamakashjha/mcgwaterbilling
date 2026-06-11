def calculate_surcharge(water_charges: float, sewer_charges: float, payment_on_time: bool) -> float:
    """Calculate surcharge.
    
    If the bill is not paid on time, a 10% surcharge is applied on the sum of
    water charges and sewer charges. Surcharge does not apply to arrears.
    """
    if not payment_on_time:
        return round((water_charges + sewer_charges) * 0.10, 2)
    return 0.0
