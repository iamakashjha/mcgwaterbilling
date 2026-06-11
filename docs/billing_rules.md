# MCG Water Billing System - Rules and Logic Documentation

This document describes the billing models, progressive slab calculations, and proration rules implemented in the MCG Water Billing system.

## 1. Metered Customers

For metered customers (Residential, Commercial, Industrial), billing is based on consumption in Kiloliters (KL) during the billing period.

### Progressive Slab Calculation

Consumption is split into predefined tiers (slabs), with each tier billed at a different rate:

* **Slab 1**: 0 to $V_1$ KL at Rate $R_1$
* **Slab 2**: $V_1$ to $V_2$ KL at Rate $R_2$
* **Slab 3**: $V_2$ and above at Rate $R_3$

For example, if slabs are:

1. 0 - 20 KL @ INR 10.0 / KL
2. 20 - 50 KL @ INR 15.0 / KL
3. 50+ KL @ INR 25.0 / KL

If a customer consumes **35 KL**, their charge is:
$$\text{Charge} = (20 \times 10.0) + ((35 - 20) \times 15.0) = 200 + 225 = \text{INR } 425$$

---

## 2. Billing Period Proration

If a billing period differs from the standard billing period (default: 30 days), the slab boundaries are scaled proportionally:

$$\text{Proration Factor} = \frac{\text{Actual Billing Days}}{\text{Standard Billing Days}}$$

The slab thresholds are multiplied by the proration factor.

* For a **15-day period** (factor = 0.5), the 0-20 KL slab scales to **0-10 KL**.
* For a **45-day period** (factor = 1.5), the 0-20 KL slab scales to **0-30 KL**.

---

## 3. Customer-Specific Rules

### Commercial Customers

* Includes a **fixed service charge** (prorated by default).
* A **surcharge rate** (default 10%) is applied to the sum of the consumption charge and the service charge.

### Industrial Customers

* Enforces a **minimum contract billing volume** (e.g., 50 KL, which is prorated). If actual consumption is lower than this minimum, the customer is billed for the minimum volume.
* Includes a **wastewater treatment fee** (default 15% of the base water charge).

### Unmetered Customers

* Charged a flat rate per billing period (prorated based on days).
