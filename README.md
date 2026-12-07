
# Employee Analytics & Data Engineering Pipeline (Week 1)
=======
# EDA
Conflict: README.md file conflict between main branch and feature/analysis

A modular Python pipeline that processes employee and department datasets, integrates external API records, generates statistical insights, and outputs visual reports.

## Key Capabilities
* **Data Validation & Modeling:** Enforces domain rules and custom error handling for employee and department records (`src/task1_oop.py`).
* **ETL & API Ingestion:** Parses CSV datasets, filters top compensation tiers, and ingests external JSON feeds (`src/task2_api.py`).
* **Exploratory Analysis & Reporting:** Computes department metrics and exports analytical plots to `reports/figures/` (`src/analysis.py`, `notebooks/analysis.ipynb`).

## Directory Layout
* `data/` — Raw input CSVs (`employees.csv`, `departments.csv`) and generated outputs (`employees.json`, `high_earners.csv`, `users.json`).
* `src/` — Core Python modules for OOP models, API/file ETL, and statistical analysis.
* `notebooks/` — Interactive Jupyter exploration (`analysis.ipynb`).
* `reports/figures/` — Exported Matplotlib visualization PNGs.

## Quick Start

```powershell
# 1. Set up virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# 2. Install packages
pip install -r requirements.txt

# 3. Execute pipeline modules
python src/task1_oop.py
python src/task2_api.py
python src/analysis.py