from deduplication.dedupe_utils import (normalize_text, normalize_amount, normalize_stage)


def build_key(event):
    startup_name = normalize_text(event.get("startup_name", ""))

    amount = normalize_amount(event.get("funding_amount", ""))

    stage = normalize_stage(event.get("funding_stage", ""))

    return (startup_name, amount, stage)


def dedupe_events(events):
    unique_events = {}

    duplicates = 0

    for event in events:

        key = build_key(event)

        if key in unique_events:
            duplicates += 1
            continue

        unique_events[key] = event

    print()

    print(f"Deduplication:"
          f" removed {duplicates}"
          f" duplicates")

    return list(unique_events.values())
