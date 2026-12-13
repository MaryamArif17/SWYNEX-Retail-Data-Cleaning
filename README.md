# Retail Transaction Data Cleaning & Validation

A Python and Pandas project focused on cleaning, validating, and analysing a simulated retail transaction dataset.

**Internship:** SWYNEX Technologies — Data Analyst Internship  
**Task:** Task 1 — Clean Transaction Records

## Project Overview

Raw datasets can contain duplicate records, invalid dates, missing values, and inconsistent category labels. These issues can affect the accuracy of data analysis.

The objective of this project was to improve the quality of a simulated retail sales dataset while preserving records that required further review.

## Tools & Technologies

- Python
- Pandas
- Visual Studio Code
- CSV files

## Dataset

The original dataset, `retail-sales-raw.csv`, contains 525 simulated retail transaction records with eight columns:

- `order_id`
- `date`
- `region`
- `category`
- `quantity`
- `unit_price`
- `unit_cost`
- `returned`

## Data Cleaning Workflow

1. Inspected the dataset structure and records.
2. Identified exact duplicate rows and repeated order IDs.
3. Removed exact duplicate copies while retaining the first occurrence.
4. Converted dates using Pandas date parsing and identified invalid dates.
5. Identified records with missing unit prices.
6. Separated records with invalid dates or missing prices into a quarantine file.
7. Standardized category labels by removing extra spaces and correcting capitalization.
8. Calculated revenue for valid, non-returned transactions.

## Results

| Metric | Result |
|---|---:|
| Original records | 525 |
| Duplicate copies removed | 25 |
| Records after deduplication | 500 |
| Invalid dates | 10 |
| Missing unit prices | 8 |
| Quarantined records | 17 |
| Valid records retained | 483 |
| Returned records | 39 |
| Non-returned records | 444 |
| Total revenue | 699,180 |

One quarantined record contained both an invalid date and a missing unit price. It was counted only once.

### Category Distribution

| Category | Records |
|---|---:|
| Electronics | 129 |
| Home | 125 |
| Office | 116 |
| Accessories | 113 |

## Revenue Calculation

Revenue was calculated using:

`Revenue = Quantity × Unit Price`

Only valid transactions with `returned = 0` were included.

**Total revenue: 699,180**

This is revenue, not profit. Unit cost was not deducted.

## Validation & Testing

Three validation cases were documented:

| Test ID | Test Case | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Missing or empty input | FAIL |
| T03 | Constraint violation | PASS |

The missing-input test produced a `FileNotFoundError` when the input CSV was temporarily renamed. The current script does not yet handle this error with a custom message.

Actual results are documented in `validation-template.csv`.

## Repository Files

| File | Description |
|---|---|
| `clean_transactions.py` | Python cleaning script |
| `retail-sales-raw.csv` | Original simulated dataset |
| `cleaned_transactions.csv` | 483 valid records |
| `quarantined_records.csv` | 17 quarantined records |
| `quality_log.txt` | Data quality summary |
| `validation-template.csv` | Validation test results |

## How to Run

### 1. Clone the repository

```bash
# Retail Transaction Data Cleaning & Validation

A Python and Pandas project focused on cleaning, validating, and analysing a simulated retail transaction dataset.

**Internship:** SWYNEX Technologies — Data Analyst Internship  
**Task:** Task 1 — Clean Transaction Records

## Project Overview

Raw datasets can contain duplicate records, invalid dates, missing values, and inconsistent category labels. These issues can affect the accuracy of data analysis.

The objective of this project was to improve the quality of a simulated retail sales dataset while preserving records that required further review.

## Tools & Technologies

- Python
- Pandas
- Visual Studio Code
- CSV files

## Dataset

The original dataset, `retail-sales-raw.csv`, contains 525 simulated retail transaction records with eight columns:

- `order_id`
- `date`
- `region`
- `category`
- `quantity`
- `unit_price`
- `unit_cost`
- `returned`

## Data Cleaning Workflow

1. Inspected the dataset structure and records.
2. Identified exact duplicate rows and repeated order IDs.
3. Removed exact duplicate copies while retaining the first occurrence.
4. Converted dates using Pandas date parsing and identified invalid dates.
5. Identified records with missing unit prices.
6. Separated records with invalid dates or missing prices into a quarantine file.
7. Standardized category labels by removing extra spaces and correcting capitalization.
8. Calculated revenue for valid, non-returned transactions.

## Results

| Metric | Result |
|---|---:|
| Original records | 525 |
| Duplicate copies removed | 25 |
| Records after deduplication | 500 |
| Invalid dates | 10 |
| Missing unit prices | 8 |
| Quarantined records | 17 |
| Valid records retained | 483 |
| Returned records | 39 |
| Non-returned records | 444 |
| Total revenue | 699,180 |

One quarantined record contained both an invalid date and a missing unit price. It was counted only once.

### Category Distribution

| Category | Records |
|---|---:|
| Electronics | 129 |
| Home | 125 |
| Office | 116 |
| Accessories | 113 |

## Revenue Calculation

Revenue was calculated using:

`Revenue = Quantity × Unit Price`

Only valid transactions with `returned = 0` were included.

**Total revenue: 699,180**

This is revenue, not profit. Unit cost was not deducted.

## Validation & Testing

Three validation cases were documented:

| Test ID | Test Case | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Missing or empty input | FAIL |
| T03 | Constraint violation | PASS |

The missing-input test produced a `FileNotFoundError` when the input CSV was temporarily renamed. The current script does not yet handle this error with a custom message.

Actual results are documented in `validation-template.csv`.

## Repository Files

| File | Description |
|---|---|
| `clean_transactions.py` | Python cleaning script |
| `retail-sales-raw.csv` | Original simulated dataset |
| `cleaned_transactions.csv` | 483 valid records |
| `quarantined_records.csv` | 17 quarantined records |
| `quality_log.txt` | Data quality summary |
| `validation-template.csv` | Validation test results |

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/MaryamArif17/SWYNEX-Retail-Data-Cleaning.git
```

### 2. Navigate to the project directory

```bash
cd SWYNEX-Retail-Data-Cleaning
```

### 3. Install Pandas

```bash
pip install pandas
```

### 4. Run the script

```bash
python clean_transactions.py
```

Keep the original input CSV in the same directory as the Python script.

## Assumptions & Limitations

- Only exact duplicate rows were removed.
- The first occurrence of each exact duplicate was retained.
- Records with invalid dates or missing unit prices were quarantined.
- Returned transactions were retained in the cleaned dataset but excluded from the revenue total.
- The dataset contains simulated practice data.
- Custom handling for missing input files is a known limitation.

## Learning Outcomes

Through this project, I practised:

- Data inspection and quality assessment.
- Data manipulation using Pandas.
- Duplicate detection and removal.
- Missing-value and date validation.
- Data standardization.
- Data quarantine and validation documentation.
- Revenue calculation and reproducible workflows.

---

**Project Focus:** Data Cleaning | Data Validation | Python | Pandas
```

### 2. Navigate to the project directory

```bash
cd SWYNEX-Retail-Data-Cleaning
```

### 3. Install Pandas

```bash
pip install pandas
```

### 4. Run the script

```bash
python clean_transactions.py
```

Keep the original input CSV in the same directory as the Python script.

## Assumptions & Limitations

- Only exact duplicate rows were removed.
- The first occurrence of each exact duplicate was retained.
- Records with invalid dates or missing unit prices were quarantined.
- Returned transactions were retained in the cleaned dataset but excluded from the revenue total.
- The dataset contains simulated practice data.
- Custom handling for missing input files is a known limitation.

## Learning Outcomes

Through this project, I practised:

- Data inspection and quality assessment.
- Data manipulation using Pandas.
- Duplicate detection and removal.
- Missing-value and date validation.
- Data standardization.
- Data quarantine and validation documentation.
- Revenue calculation and reproducible workflows.

---

**Project Focus:** Data Cleaning | Data Validation | Python | Pandas
