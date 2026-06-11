from typing import List, Tuple, Dict

def calculate_slab_charges(consumption: float, slabs: List[Tuple[float, float]], factor: float = 1.0) -> Tuple[float, Dict[str, float]]:
    """Calculate progressive slab charges.
    
    slabs: A list of (width, rate) tuples. For example, [(10.0, 2.50), (10.0, 5.00), (10.0, 8.00), (float('inf'), 10.00)]
    factor: The proration factor (typically 1.0 for full months, partial for prorated months).
    
    Returns a tuple of (total_charge, breakdown_dictionary).
    """
    if consumption < 0:
        raise ValueError("Consumption cannot be negative")
        
    breakdown = {}
    remaining = consumption
    total_charge = 0.0
    
    current_lower = 0.0
    for i, (width, rate) in enumerate(slabs):
        if remaining <= 0:
            break
            
        scaled_width = width * factor if width != float('inf') else float('inf')
        applicable = min(remaining, scaled_width)
        
        charge = round(applicable * rate, 2)
        total_charge += charge
        
        current_upper = current_lower + scaled_width
        label = f"slab_{current_lower}_to_{current_upper if current_upper != float('inf') else 'above'}"
        breakdown[label] = charge
        
        remaining -= applicable
        current_lower = current_upper
        
    return round(total_charge, 2), breakdown
