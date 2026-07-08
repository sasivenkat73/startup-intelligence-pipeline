STAGE_MAPPING = {
    "seed funding": "SEED", "seed round": "SEED", "seed": "SEED",
    "pre-seed": "PRE_SEED", "pre seed": "PRE_SEED",
    "pre-series a": "PRE_SERIES_A", "pre series a": "PRE_SERIES_A",
    "series a": "SERIES_A", "series b": "SERIES_B", "series c": "SERIES_C", "series d": "SERIES_D",
    "series e": "SERIES_E",
    "series-a": "SERIES_A", "series-b": "SERIES_B", "series-c": "SERIES_C", "series-d": "SERIES_D",
    "series-e": "SERIES_E",
    "institutional funding": "INSTITUTIONAL",
    "debt funding": "DEBT",
    "venture round": "VENTURE",
    "growth round": "GROWTH"
}

def normalize_stage(stage):
    if not stage:
        return ""
    stage = stage.lower().strip()
    return STAGE_MAPPING.get(stage, stage.upper())

def normalize_amount(amount):
    if not amount:
        return ""
    amount = amount.strip()
    amount = amount.replace("Rs ", "₹")
    amount = amount.replace("Rs.", "₹")
    return amount

def normalize_investors(investors):
    if not investors:
        return []
    cleaned = []
    for investor in investors:
        investor = investor.strip()
        if investor:
            cleaned.append(investor)
    return list(set(cleaned))

def normalize_event(event):
    event["funding_stage"] = (normalize_stage(event.get("funding_stage", "")))
    event["funding_amount"] = (normalize_amount(event.get("funding_amount", "")))
    event["investors"] = (normalize_investors(event.get("investors", [])))
    return event

def normalize_events(events):
    normalized = []
    for event in events:
        normalized.append(normalize_event(event))
    return normalized