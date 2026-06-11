from .models.consumer import Consumer
from .models.result import BillResult
from .calculators.residential_metered import calculate_residential_metered
from .calculators.residential_unmetered import calculate_residential_unmetered
from .calculators.group_housing_metered import calculate_group_housing_metered
from .calculators.group_housing_unmetered import calculate_group_housing_unmetered
from .calculators.institutional_metered import calculate_institutional_metered
from .calculators.commercial_metered import calculate_commercial_metered
from .calculators.industrial_metered import calculate_industrial_metered
from .calculators.commercial_unmetered import calculate_commercial_unmetered

__all__ = [
    "Consumer",
    "BillResult",
    "calculate_bill",
]

def calculate_bill(consumer: Consumer) -> BillResult:
    """Calculate the water bill for a consumer based on their category."""
    category = consumer.category.lower()
    
    if category == "residential_metered":
        return calculate_residential_metered(consumer)
    elif category == "residential_unmetered":
        return calculate_residential_unmetered(consumer)
    elif category == "group_housing_metered":
        return calculate_group_housing_metered(consumer)
    elif category == "group_housing_unmetered":
        return calculate_group_housing_unmetered(consumer)
    elif category == "institutional_metered":
        return calculate_institutional_metered(consumer)
    elif category == "commercial_metered":
        return calculate_commercial_metered(consumer)
    elif category == "industrial_metered":
        return calculate_industrial_metered(consumer)
    elif category in ("commercial_unmetered", "industrial_unmetered", "institutional_unmetered"):
        return calculate_commercial_unmetered(consumer)
    else:
        raise ValueError(f"Unknown consumer category: {consumer.category}")
