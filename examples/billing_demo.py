from datetime import date
import os
import sys

# Add root folder to path so python can find the local package
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from mcgwaterbilling import Consumer, calculate_bill

def main():
    print("=== Restructured MCG Water Billing System Demo ===")
    
    # 1. HUDA Residential Metered (Dec 2025 - Apr 2026)
    consumer_res = Consumer(
        consumer_number="12131612202731",
        category="residential_metered",
        start_date=date(2025, 12, 1),
        end_date=date(2026, 4, 15),
        current_reading=164.0,
        previous_reading=0.0
    )
    result_res = calculate_bill(consumer_res)
    print("\n--- HUDA Residential Customer (Metered) ---")
    print(f"Consumer Number: {result_res.consumer_number}")
    print(f"Billing Period : {result_res.start_date} to {result_res.end_date} ({result_res.total_days} days)")
    print(f"Consumption    : {consumer_res.consumption} KL")
    print(f"Water Charges  : INR {result_res.water_charges}")
    print(f"Sewer (20%)    : INR {result_res.sewer_charges}")
    print(f"Total Payable  : INR {result_res.total_payable}")
    
    # 2. HUDA Commercial Unmetered (Jan 2026 - Apr 2026)
    consumer_comm = Consumer(
        consumer_number="12131612202731",
        category="commercial_unmetered",
        start_date=date(2026, 1, 1),
        end_date=date(2026, 4, 15),
        plot_size=1531.0,
        wastewater_applicable=True
    )
    result_comm = calculate_bill(consumer_comm)
    print("\n--- HUDA Commercial Customer (Unmetered) ---")
    print(f"Consumer Number: {result_comm.consumer_number}")
    print(f"Billing Period : {result_comm.start_date} to {result_comm.end_date} ({result_comm.total_days} days)")
    print(f"Plot Size      : {consumer_comm.plot_size} Sq. Meters")
    print(f"Water Charges  : INR {result_comm.water_charges} (includes 150% commercial surcharge)")
    print(f"Sewer (20%)    : INR {result_comm.sewer_charges}")
    print(f"Wastewater (70%): INR {result_comm.wastewater_charges}")
    print(f"Total Payable  : INR {result_comm.total_payable}")

if __name__ == "__main__":
    main()
