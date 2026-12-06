# CSV Finance Cleaner (`csv-finance-cleaner`)

A lightweight, zero-dependency Python CLI tool that cleans, standardizes, and summarizes messy financial CSV exports from banks, crypto platforms, and budgeting apps.

## Features

- **Automatic Column Mapping:** Detects common column variations (`Date`, `Transaction Date`, `Amount`, `Value`, `Description`, `Details`, `Currency`).
- **Standardized Formatting:** Normalizes dates to `YYYY-MM-DD` and cleans currency symbols/commas into standard floating-point numbers.
- **Smart Categorization:** Automatically tags transactions (e.g., *Groceries*, *Transport*, *Subscriptions*, *Income*) using customizable keyword rules.
- **Monthly Summary Report:** Generates a clean terminal breakdown of total income, expenses, and net balance alongside the cleaned output CSV.

## Quick Start

### Requirements
- Python 3.8 or higher (uses only the Python Standard Library — no `pip install` required).

### Usage

Run the script from your terminal passing your raw CSV file:

```bash
python cleaner.py sample_transactions.csv -o cleaned_transactions.csv
