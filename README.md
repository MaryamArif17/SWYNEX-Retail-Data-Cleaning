# 🧹 Retail Data Cleaning & Quality Analysis

\<p align="center">
&#x20; \<strong>Turning raw retail transactions into clean, reliable, analysis-ready data.\</strong>
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white](https://img.shields.io/badge/Python-3.13-blue?logo=python\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Pandas-Data%20Cleaning-150458?logo=pandas&logoColor=white](https://img.shields.io/badge/Pandas-Data%20Cleaning-150458?logo=pandas\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Project-Data%20Quality-2ea44f](https://img.shields.io/badge/Project-Data%20Quality-2ea44f)" />
&#x20; \<img src="[https://img.shields.io/badge/Status-Completed-success](https://img.shields.io/badge/Status-Completed-success)" />
\</p>

---

## 📌 Project Overview

This project focuses on cleaning and validating a simulated retail sales dataset using **Python and Pandas**.

The objective was to identify duplicate records, handle invalid dates, detect missing prices, standardize category labels, and produce reliable datasets for further analysis.

The original dataset was preserved throughout the process.

## 📊 Project at a Glance

| Metric                         |      Result |
| :----------------------------- | ----------: |
| Original records               |     **525** |
| Exact duplicate copies removed |      **25** |
| Records after deduplication    |     **500** |
| Valid cleaned records          |     **483** |
| Quarantined records            |      **17** |
| Non-returned revenue           | **699,180** |

## 🛠️ Tools & Technologies

- **Python** – Data processing
- **Pandas** – Data cleaning and validation
- **CSV** – Dataset storage
- **GitHub** – Project documentation and version control

## ⚙️ Data Cleaning Workflow

```mermaid
flowchart TD
    A["Raw Dataset<br/>525 Records"] --> B["Inspect Data"]
    B --> C["Remove Exact Duplicates"]
    C --> D["500 Records"]
    D --> E["Validate Dates & Prices"]
    E --> F["Standardize Categories"]
    F --> G["483 Valid Records"]
    E --> H["17 Quarantined Records"]
    G --> I["Calculate Revenue"]
    I --> J["Cleaned Dataset & Quality Log"]
```

## 🔍 Cleaning Operations

| Operation                | Action                                                        |
| ------------------------ | ------------------------------------------------------------- |
| Duplicate detection      | Identified and removed 25 exact duplicate copies              |
| Date validation          | Detected records containing invalid dates                     |
| Missing values           | Identified missing `unit_price` values                        |
| Quarantine               | Separated records with invalid dates or missing prices        |
| Category standardization | Removed extra spaces and standardized category capitalization |
| Revenue calculation      | Calculated revenue for valid, non-returned transactions       |

## 📈 Category Distribution

| Category    | Records |
| ----------- | ------: |
| Electronics |     129 |
| Home        |     125 |
| Office      |     116 |
| Accessories |     113 |
| **Total**   | **483** |

## 💰 Revenue Calculation

Revenue was calculated using:

```python
revenue = quantity * unit_price
```

Only valid, non-returned transactions were included.

**Total revenue: 699,180.00**

*Note: This represents sales revenue, not profit, because costs were not deducted.*

## ✅ Data Validation

Three validation scenarios were documented.

| Test ID | Validation Scenario              | Result |
| ------- | -------------------------------- | ------ |
| T01     | Normal input processing          | ✅ PASS |
| T02     | Missing input file               | ❌ FAIL |
| T03     | Invalid dates and missing prices | ✅ PASS |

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

**1. Clone the repository**

```bash
git clone <repository-url>
```

**2. Navigate to the project folder**

```bash
cd SWYNEX-Retail-Data-Cleaning
```

**3. Install the required library**

```bash
pip install pandas
```

**4. Run the script**

```bash
python clean_transactions.py
```

The script generates the cleaned dataset, quarantined records, and quality log.

## 📚 Key Learnings

- Practical data cleaning with Pandas.
- Identifying and handling duplicate records.
- Detecting missing and invalid values.
- Applying data validation rules.
- Maintaining data quality and reproducibility.
- Documenting testing results and limitations.

---

\<p align="center">   \<strong>Data Analyst Internship | SWYNEX Technologies\</strong>   \<br/>   \<sub>Task 01 — Retail Transaction Data Cleaning\</sub> \</p>
