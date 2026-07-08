import re

from models.validation_result import ValidationResult

VALID_STAGES = {
    "PRE_SEED",
    "SEED",
    "PRE_SERIES_A",
    "SERIES_A",
    "SERIES_B",
    "SERIES_C",
    "SERIES_D",
    "SERIES_E",
    "SERIES_F",
    "SERIES_G",
    "SERIES_H",
    "INSTITUTIONAL",
    "DEBT",
    "VENTURE",
    "GROWTH"}

AMOUNT_PATTERN = re.compile(r"(\$|₹|Rs\.?|INR)")

def validate_startup_name(event, reasons):
    startup_name = event.get("startup_name", "").strip()
    if not startup_name:
        reasons.append("Missing startup name")
        return 100
    return 0

def validate_funding_amount(event, reasons):
    funding_amount = event.get("funding_amount", "").strip()
    if not funding_amount:
        reasons.append("Missing funding amount")
        return 40
    return 0


def validate_stage(event, reasons):
    stage = event.get("funding_stage", "").strip()
    if not stage:
        reasons.append("Missing funding stage")
        return 10

    if stage not in VALID_STAGES:
        reasons.append(f"Unknown stage: {stage}")
        return 15

    return 0

def validate_investors(event, reasons):
    investors = event.get("investors", [])
    if not investors:
        reasons.append("No investors found")
        return 10

    return 0


def validate_amount_format(event, reasons):
    amount = event.get("funding_amount", "")
    if not amount:
        return 0

    if not AMOUNT_PATTERN.search(amount):
        reasons.append("Invalid funding amount format")
        return 20

    return 0

def validate_article_category(event, reasons):
    category = event.get("article_category", "")

    if category in {"analysis","opinion","fund_launch"}:
        reasons.append(f"Article category: {category}")
        return 100

    return 0

def validate_amount_exists_in_article(event, article_content, reasons):
    amount = event.get("funding_amount", "")
    if not amount:
        return 0

    normalized_article = (article_content.lower())
    if amount.lower() not in normalized_article:
        reasons.append("Funding amount not found in article")
        return 30

    return 0

def validate_event(event, article_content):
    score = 100
    reasons = []
    score -= validate_startup_name(event, reasons)
    score -= validate_funding_amount(event, reasons)
    score -= validate_stage(event, reasons)
    score -= validate_investors(event, reasons)
    score -= validate_amount_format(event, reasons)
    score -= validate_article_category(event, reasons)
    score -= validate_amount_exists_in_article(event, article_content, reasons)
    score = max(score, 0)
    return ValidationResult(event=event, score=score, is_valid=score >= 70, reasons=reasons)


def validate_events(events, article_content):
    results = []
    for event in events:
        results.append(validate_event(event, article_content))
    return results