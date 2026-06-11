from dataclasses import dataclass, field
from datetime import date
from typing import Dict

@dataclass
class BillResult:
    consumer_number: str
    category: str
    start_date: date
    end_date: date
    total_days: int
    water_charges: float
    sewer_charges: float
    wastewater_charges: float
    surcharge: float
    arrears: float
    total_payable: float
    breakdown: Dict[str, float] = field(default_factory=dict)
