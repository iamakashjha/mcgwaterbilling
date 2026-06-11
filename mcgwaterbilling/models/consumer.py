from dataclasses import dataclass
from datetime import date
from typing import Optional

@dataclass
class Consumer:
    consumer_number: str
    category: str  # e.g., 'residential_metered', 'commercial_unmetered', etc.
    start_date: date
    end_date: date
    plot_size: float = 0.0  # in Sq. Meters
    previous_reading: float = 0.0
    current_reading: float = 0.0
    arrears: float = 0.0
    payment_on_time: bool = True
    wastewater_applicable: Optional[bool] = None  # None means auto-determine

    @property
    def is_huda(self) -> bool:
        """Auto-detect if a consumer is HUDA (HSVP) or ULB based on the prefix of their consumer number.
        
        HUDA Prefixes: 131419, 121316, 121317, 131511
        ULB Prefixes: 131512, 131510
        """
        huda_prefixes = {"131419", "121316", "121317", "131511"}
        ulb_prefixes = {"131512", "131510"}
        
        prefix = self.consumer_number[:6]
        if prefix in huda_prefixes:
            return True
        if prefix in ulb_prefixes:
            return False
            
        # Default to HUDA if prefix is not recognized
        return True

    @property
    def consumption(self) -> float:
        """The consumption of water in KL (for metered connections)."""
        return max(0.0, self.current_reading - self.previous_reading)

    @property
    def total_days(self) -> int:
        """The total number of days in the billing period (inclusive)."""
        if self.start_date > self.end_date:
            raise ValueError("start_date cannot be after end_date")
        return (self.end_date - self.start_date).days + 1
