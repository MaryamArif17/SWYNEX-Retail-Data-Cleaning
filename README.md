# 🧹 Retail Data Cleaning & Quality Analysis

<div align="center">

**Turning raw retail transactions into clean, reliable, analysis-ready data.**

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Cleaning-150458?logo=pandas&logoColor=white)
![Data Quality](https://img.shields.io/badge/Project-Data%20Quality-2ea44f)
![Status](https://img.shields.io/badge/Status-Completed-success)

</div>

---

## 📌 Project Overview

This project focuses on cleaning and validating a simulated retail sales dataset using **Python and Pandas**.

The objective was to identify duplicate records, handle invalid dates, detect missing prices, standardize category labels, and produce reliable datasets for further analysis.

The original dataset was preserved throughout the process.

## 📊 Project at a Glance

| Metric | Result |
|:---|---:|
| Original records | **525** |
| Exact duplicate copies removed | **25** |
| Records after deduplication | **500** |
| Valid cleaned records | **483** |
| Quarantined records | **17** |
| Non-returned revenue | **699,180** |

## 🛠️ Tools & Technologies

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/CSV-Data%20Files-217346?style=flat" />
  <img src="https://img.shields.io/badge/GitHub-Version%20Control-181717?style=flat&logo=github&logoColor=white" />
</p>

## ⚙️ Data Cleaning Workflow

<div align="center">

**525 Raw Records**

⬇️

**Inspect Dataset & Identify Duplicates**

⬇️

**Remove 25 Exact Duplicate Copies**

⬇️

**500 Records After Deduplication**

⬇️

**Validate Dates & Check Missing Prices**

↙️　　　　　　　　　↘️

**483 Valid Records**　　　 **17 Quarantined Records**

⬇️

**Standardize Categories & Calculate Revenue**

⬇️

**Final Cleaned Dataset + Quality Log**

</div>
```

## 🔍 Cleaning Operations

| Operation | Action |
|:---|:---|
| Duplicate detection | Identified and removed 25 exact duplicate copies |
| Date validation | Detected records containing invalid dates |
| Missing values | Identified missing `unit_price` values |
| Quarantine | Separated records with invalid dates or missing prices |
| Category standardization | Removed extra spaces and standardized category capitalization |
| Revenue calculation | Calculated revenue for valid, non-returned transactions |

## 📈 Category Distribution

| Category | Records |
|:---|---:|
| Electronics | 129 |
| Home | 125 |
| Office | 116 |
| Accessories | 113 |
| **Total** | **483** |

## 💰 Revenue Calculation

Revenue was calculated using:

```python
revenue = quantity * unit_price
```

Only valid, non-returned transactions were included.

<div align="center">

### 💵 699,180.00
**Total Non-Returned Revenue**

</div>

*Note: This represents sales revenue, not profit, because costs were not deducted.*

## ✅ Data Validation

Three validation scenarios were documented.

| Test ID | Validation Scenario | Result |
|:---|:---|:---:|
| T01 | Normal input processing | ✅ PASS |
| T02 | Missing input file | ❌ FAIL |
| T03 | Invalid dates and missing prices | ✅ PASS |

**Known limitation:** The script currently raises a `FileNotFoundError` when the input file is missing instead of displaying a custom error message. This limitation is documented in the validation results.

## 📁 Repository Structure

```text
SWYNEX-Retail-Data-Cleaning/
│
├── clean_transactions.py
├── retail-sales-raw.csv
├── cleaned_transactions.csv
├── quarantined_records.csv
├── quality_log.txt
├── validation-template.csv
└── README.md
```

## 🚀 How to Run

**1. Install the required library**

```bash
pip install pandas
```

**2. Run the Python script**

```bash
python clean_transactions.py
```

The script processes the input CSV and generates the cleaned dataset, quarantined records, and quality log.

## 📚 Key Learnings

- Practical data
