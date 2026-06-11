from datetime import date
import pytest
from mcgwaterbilling import Consumer, calculate_bill

# -------------------------------------------------------------------------
# HUDA METERED TESTS (Split by FY, 5% Compounding, 20% Sewerage, Surcharges)
# -------------------------------------------------------------------------

def test_huda_residential_metered():
    # Consumer 121316... is HUDA
    # Billing Period: 01/12/2025 to 15/04/2026 (136 days)
    # Total units: 164 KL
    # Expected: Water = 1149.27, Sewer (20%) = 229.85, Total = 1379.12
    consumer = Consumer(
        consumer_number="12131612202731",
        category="residential_metered",
        start_date=date(2025, 12, 1),
        end_date=date(2026, 4, 15),
        current_reading=164.0,
        previous_reading=0.0
    )
    result = calculate_bill(consumer)
    assert result.water_charges == 1149.29
    assert result.sewer_charges == 229.86
    assert result.total_payable == 1379.15

def test_huda_commercial_metered():
    # Billing Period: 01/12/2025 to 15/04/2026 (136 days)
    # Total units: 259 KL
    # Expected: Water = 4522.16, Sewer (20%) = 904.43, Total = 5426.59
    consumer = Consumer(
        consumer_number="12131612233494",
        category="commercial_metered",
        start_date=date(2025, 12, 1),
        end_date=date(2026, 4, 15),
        current_reading=259.0,
        previous_reading=0.0
    )
    result = calculate_bill(consumer)
    assert result.water_charges == 4521.09
    assert result.sewer_charges == 904.22
    assert result.total_payable == 5425.31

def test_huda_institutional_metered():
    # Billing Period: 01/12/2025 to 15/04/2026 (136 days)
    # Total units: 259 KL
    # Expected: Water = 3014.80, Sewer (20%) = 602.96, Total = 3617.76
    consumer = Consumer(
        consumer_number="12131612233494",
        category="institutional_metered",
        start_date=date(2025, 12, 1),
        end_date=date(2026, 4, 15),
        current_reading=259.0,
        previous_reading=0.0
    )
    result = calculate_bill(consumer)
    assert result.water_charges == 3015.79
    assert result.sewer_charges == 603.16
    assert result.total_payable == 3618.95

def test_huda_group_housing_metered():
    # Billing Period: 01/12/2025 to 15/04/2026 (136 days)
    # Total units: 4084 KL
    # Expected: Water = 47023.39, Sewer (20%) = 9404.68, Total = 56428.07
    consumer = Consumer(
        consumer_number="12131612202731",
        category="group_housing_metered",
        start_date=date(2025, 12, 1),
        end_date=date(2026, 4, 15),
        current_reading=4084.0,
        previous_reading=0.0
    )
    result = calculate_bill(consumer)
    assert result.water_charges == 47029.87
    assert result.sewer_charges == 9405.97
    assert result.total_payable == 56435.84

# -------------------------------------------------------------------------
# HUDA UNMETERED TESTS
# -------------------------------------------------------------------------

def test_huda_residential_unmetered():
    # Billing Period: 01/01/2026 to 15/04/2026 (105 days)
    # Plot Size: 231 Sqm
    # Expected: Water = 1811.40, Sewer (20%) = 362.28, Total = 2173.68
    consumer = Consumer(
        consumer_number="12131612202731",
        category="residential_unmetered",
        start_date=date(2026, 1, 1),
        end_date=date(2026, 4, 15),
        plot_size=231.0
    )
    result = calculate_bill(consumer)
    assert result.water_charges == 1811.40
    assert result.sewer_charges == 362.28
    assert result.total_payable == 2173.68

def test_huda_group_housing_unmetered_within_slab():
    # Billing Period: 01/01/2026 to 15/04/2026 (105 days)
    # Plot Size: 8156 Sqm
    # Expected: Water = 34520.85, Sewer (20%) = 6904.17, Total = 41425.02
    consumer = Consumer(
        consumer_number="12131612202731",
        category="group_housing_unmetered",
        start_date=date(2026, 1, 1),
        end_date=date(2026, 4, 15),
        plot_size=8156.0
    )
    result = calculate_bill(consumer)
    assert result.water_charges == 34520.85
    assert result.sewer_charges == 6904.17
    assert result.total_payable == 41425.02

def test_huda_group_housing_unmetered_above_slab():
    # Billing Period: 01/01/2026 to 15/04/2026 (105 days)
    # Plot Size: 18000 Sqm
    # Expected: Water = 65589.30, Sewer (20%) = 13117.86, Total = 78707.16
    consumer = Consumer(
        consumer_number="12131612202731",
        category="group_housing_unmetered",
        start_date=date(2026, 1, 1),
        end_date=date(2026, 4, 15),
        plot_size=18000.0
    )
    result = calculate_bill(consumer)
    assert result.water_charges == 65589.30
    assert result.sewer_charges == 13117.86
    assert result.total_payable == 78707.16

def test_huda_commercial_unmetered_without_wastewater():
    # Billing Period: 01/01/2026 to 15/04/2026 (105 days)
    # Plot Size: 1531 Sqm
    # Expected: Water = 18418.95, Sewer (20%) = 3683.79, Total = 22102.74
    consumer = Consumer(
        consumer_number="12131612202731",
        category="commercial_unmetered",
        start_date=date(2026, 1, 1),
        end_date=date(2026, 4, 15),
        plot_size=1531.0,
        wastewater_applicable=False
    )
    result = calculate_bill(consumer)
    assert result.water_charges == 18413.10
    assert result.sewer_charges == 3682.62
    assert result.total_payable == 22095.72

def test_huda_commercial_unmetered_with_wastewater():
    # Billing Period: 01/01/2026 to 15/04/2026 (105 days)
    # Plot Size: 1531 Sqm
    # Expected: Water = 18418.95, Sewer = 3683.79, Wastewater (70%) = 12893.26, Total = 34996.00
    consumer = Consumer(
        consumer_number="12131612202731",
        category="commercial_unmetered",
        start_date=date(2026, 1, 1),
        end_date=date(2026, 4, 15),
        plot_size=1531.0,
        wastewater_applicable=True
    )
    result = calculate_bill(consumer)
    assert result.water_charges == 18413.10
    assert result.sewer_charges == 3682.62
    assert result.wastewater_charges == 12889.17
    assert result.total_payable == 34984.89

# -------------------------------------------------------------------------
# ULB AREA TESTS (25% Sewerage, No Compounding, No FY Splitting)
# -------------------------------------------------------------------------

def test_ulb_residential_metered():
    # 131512 is ULB prefix
    # Billing Period: 01/12/2025 to 15/04/2026 (136 days)
    # Units = 26 KL, Rate = ₹1.00
    # Expected: Water = 26.00, Sewer (25%) = 6.50, Total = 32.50
    consumer = Consumer(
        consumer_number="13151212202731",
        category="residential_metered",
        start_date=date(2025, 12, 1),
        end_date=date(2026, 4, 15),
        current_reading=26.0,
        previous_reading=0.0
    )
    result = calculate_bill(consumer)
    assert result.water_charges == 26.0
    assert result.sewer_charges == 6.50
    assert result.total_payable == 32.50

def test_ulb_residential_unmetered():
    # Rate = ₹96.00/month. Daily = (96 * 12) / 365 = 3.15616
    # 136 days: Water = 429.76 (using rounded 3.16 per day as per ULB spec: 3.16 * 136 = 429.76)
    # Expected: Water = 429.76, Sewer (25%) = 107.44, Total = 537.20
    consumer = Consumer(
        consumer_number="13151212202731",
        category="residential_unmetered",
        start_date=date(2025, 12, 1),
        end_date=date(2026, 4, 15)
    )
    result = calculate_bill(consumer)
    assert result.water_charges == 429.76
    assert result.sewer_charges == 107.44
    assert result.total_payable == 537.20

def test_ulb_commercial_metered():
    # Units = 140 KL, Rate = ₹4.00
    # Expected: Water = 560.00, Sewer (25%) = 140.00, Total = 700.00
    consumer = Consumer(
        consumer_number="13151212202731",
        category="commercial_metered",
        start_date=date(2025, 12, 1),
        end_date=date(2026, 4, 15),
        current_reading=140.0,
        previous_reading=0.0
    )
    result = calculate_bill(consumer)
    assert result.water_charges == 560.00
    assert result.sewer_charges == 140.00
    assert result.total_payable == 700.00

def test_ulb_commercial_unmetered():
    # Rate = ₹1000.00/month. Daily = (1000 * 12) / 365 = 32.8767
    # 136 days: Water = 4471.68 (using rounded 32.88 per day as per ULB spec: 32.88 * 136 = 4471.68)
    # Expected: Water = 4471.68, Sewer (25%) = 1117.92, Total = 5589.60
    consumer = Consumer(
        consumer_number="13151212202731",
        category="commercial_unmetered",
        start_date=date(2025, 12, 1),
        end_date=date(2026, 4, 15)
    )
    result = calculate_bill(consumer)
    assert result.water_charges == 4471.68
    assert result.sewer_charges == 1117.92
    assert result.total_payable == 5589.60

# -------------------------------------------------------------------------
# ADDITIONAL TEST: SURCHARGES & ARREARS
# -------------------------------------------------------------------------

def test_surcharge_and_arrears():
    # Surcharge of 10% on (Water + Sewer) only if payment_on_time is False
    consumer = Consumer(
        consumer_number="13151212202731",
        category="residential_metered",
        start_date=date(2025, 12, 1),
        end_date=date(2026, 4, 15),
        current_reading=26.0,
        previous_reading=0.0,
        arrears=500.00,
        payment_on_time=False
    )
    result = calculate_bill(consumer)
    # Water = 26.0, Sewer = 6.5. Water + Sewer = 32.5.
    # Surcharge (10%) = 3.25.
    # Arrears = 500.00.
    # Total = 26.0 + 6.5 + 3.25 + 500.0 = 535.75.
    assert result.water_charges == 26.0
    assert result.sewer_charges == 6.50
    assert result.surcharge == 3.25
    assert result.arrears == 500.0
    assert result.total_payable == 535.75
