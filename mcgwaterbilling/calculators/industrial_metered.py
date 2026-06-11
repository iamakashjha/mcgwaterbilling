from ..models.consumer import Consumer
from ..models.result import BillResult
from .commercial_metered import calculate_commercial_metered

def calculate_industrial_metered(consumer: Consumer) -> BillResult:
    """Calculate industrial metered water bill. Identical to commercial metered."""
    result = calculate_commercial_metered(consumer)
    # Ensure category is correctly marked as industrial_metered
    result.category = consumer.category
    return result
