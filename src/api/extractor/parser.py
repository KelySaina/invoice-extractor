import re
import json
import os

# Load invoice terms JSON (adjust path if needed)
BASE_DIR = os.path.dirname(__file__)
DICT_PATH = os.path.join(BASE_DIR, "invoice_terms.json")

with open(DICT_PATH, "r", encoding="utf-8") as f:
    invoice_terms = json.load(f)

def normalize_text(text):
    """Remove unwanted characters and normalize spaces/line breaks"""
    text = text.replace("\f", " ").replace("\r", " ").replace("\n", " ")
    text = re.sub(r"\s+", " ", text)  # collapse multiple spaces
    return text.strip()

def extract_field(text, keywords, pattern_type="default"):
    """Try multiple regex patterns to capture field value"""
    for kw in keywords:
        kw_lower = kw.lower()
        # Pattern 1: Keyword: value
        pattern1 = re.compile(rf"{re.escape(kw_lower)}[:\s\-]+([^\n]+)", re.IGNORECASE)
        match = pattern1.search(text)
        if match:
            return match.group(1).strip()
        # Pattern 2: Keyword on one line, value on next
        pattern2 = re.compile(rf"{re.escape(kw_lower)}.*? ([0-9A-Z/]+)", re.IGNORECASE)
        match = pattern2.search(text)
        if match:
            return match.group(1).strip()
        # Pattern 3: Amounts (for total, subtotal, tax, shipping)
        if pattern_type == "amount":
            pattern3 = re.compile(rf"{re.escape(kw_lower)}.*?([$€£]\s?\d+[.,]?\d*)", re.IGNORECASE)
            match = pattern3.search(text)
            if match:
                return match.group(1).strip()
    return None

def parse_invoice_text(text: str, dictionary: dict = invoice_terms) -> dict:
    text = normalize_text(text)
    results = {}
    for field, keywords in dictionary.items():
        if field in ["total", "subtotal", "tax", "shipping_cost", "amount_paid", "balance_due"]:
            results[field] = extract_field(text, keywords, pattern_type="amount")
        else:
            results[field] = extract_field(text, keywords)
    return {k: v for k, v in results.items() if v}

# python3 /vagrant/src/api/main.py