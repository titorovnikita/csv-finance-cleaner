import argparse
import csv
import re
from datetime import datetime
from pathlib import Path

CATEGORY_RULES = {
    "Groceries": ["supermarket", "albert heijn", "lidl", "aldi", "jumbo", "grocery", "market"],
    "Transport": ["uber", "ns ", "fuel", "shell", "parking", "transit", "train"],
    "Subscriptions": ["netflix", "spotify", "apple", "google", "github", "claude", "amazon prime"],
    "Dining": ["restaurant", "cafe", "coffee", "mcdonalds", "burger", "pizza"],
    "Income": ["salary", "payroll", "refund", "deposit", "dividend"],
}

DATE_FORMATS = ["%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y", "%d-%m-%Y", "%Y/%m/%d %H:%M:%S", "%Y-%m-%d %H:%M:%S"]


def parse_date(raw_date: str) -> str:
    raw_date = raw_date.strip()
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(raw_date, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return raw_date


def parse_amount(raw_amount: str) -> float:
    cleaned = re.sub(r"[^\d,.-]", "", raw_amount.strip())
    if "," in cleaned and "." in cleaned:
        if cleaned.rfind(",") > cleaned.rfind("."):
            cleaned = cleaned.replace(".", "").replace(",", ".")
        else:
            cleaned = cleaned.replace(",", "")
    elif "," in cleaned:
        cleaned = cleaned.replace(",", ".")
    try:
        return round(float(cleaned), 2)
    except ValueError:
        return 0.0


def categorize(description: str, amount: float) -> str:
    desc_lower = description.lower()
    for category, keywords in CATEGORY_RULES.items():
        if any(kw in desc_lower for kw in keywords):
            return category
    return "Income" if amount > 0 else "Uncategorized"


def find_column(headers: list[str], candidates: list[str]) -> str | None:
    lower_map = {h.lower().strip(): h for h in headers}
    for candidate in candidates:
        if candidate in lower_map:
            return lower_map[candidate]
    return None


def clean_csv(input_path: Path, output_path: Path) -> None:
    with input_path.open(mode="r", encoding="utf-8-sig", newline="") as infile:
        reader = csv.DictReader(infile)
        if not reader.fieldnames:
            raise ValueError("Input CSV file is empty or missing headers.")

        date_col = find_column(reader.fieldnames, ["date", "transaction date", "booking date", "timestamp"])
        desc_col = find_column(reader.fieldnames, ["description", "details", "merchant", "memo", "narrative"])
        amt_col = find_column(reader.fieldnames, ["amount", "value", "total", "price"])
        curr_col = find_column(reader.fieldnames, ["currency", "curr", "ccy"])

        if not all([date_col, desc_col, amt_col]):
            raise ValueError(f"Could not detect required columns. Found headers: {reader.fieldnames}")

        cleaned_rows = []
        total_income = 0.0
        total_expenses = 0.0

        for row in reader:
            date_val = parse_date(row[date_col])
            desc_val = " ".join(row[desc_col].split())
            amt_val = parse_amount(row[amt_col])
            curr_val = row[curr_col].strip().upper() if curr_col and row.get(curr_col) else "EUR"
            cat_val = categorize(desc_val, amt_val)

            if amt_val >=
