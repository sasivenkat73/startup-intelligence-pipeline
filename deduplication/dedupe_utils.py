import re


def normalize_text(text):
    if not text:
        return ""

    text = text.lower()

    text = text.strip()

    text = re.sub(r"\s+", " ", text)

    return text


def normalize_amount(amount):
    if not amount:
        return ""

    amount = amount.lower()

    amount = (amount.replace("₹", "").replace("rs.", "").replace("rs", "").replace(",", ""))

    amount = amount.strip()

    return amount


def normalize_stage(stage):
    if not stage:
        return ""

    stage = stage.lower().strip()
    stage = re.sub("-", "", stage)
    return stage.strip()
