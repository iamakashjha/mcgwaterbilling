# MCG Water Billing System

A python package to calculate and prorate water utility bills for different customer profiles (Residential, Commercial, Industrial, and Unmetered) based on progressive volumetric slab tariffs.

## Folder Structure

```text
mcgwaterbilling/
├── tariffs/
│   ├── residential.csv
│   ├── commercial.csv
│   ├── industrial.csv
│   └── unmetered.csv
├── mcgwaterbilling/
│   ├── __init__.py
│   ├── models.py
│   ├── slabs.py
│   ├── tariff_loader.py
│   ├── proration.py
│   ├── residential.py
│   ├── commercial.py
│   ├── industrial.py
│   ├── unmetered.py
│   └── exceptions.py
├── tests/
│   └── test_billing.py
├── docs/
│   └── billing_rules.md
├── examples/
│   └── billing_demo.py
└── pyproject.toml
```

## Running the Demo

To run the demonstration script and see how various bills are computed:

```bash
python examples/billing_demo.py
```

## Running Tests

To run the test suite (requires `pytest`):

```bash
pip install pytest
pytest
```
