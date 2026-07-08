FUNDING_SIGNALS = [
    "raises",
    "raised",
    "funding",
    "secures",
    "secured",
    "bags",
    "investment",
    "backed by",
    "led by",
    "seed",
    "series a",
    "series b",
    "series c",
    "series d",
    "series e",
    "series f",
    "series g",
    "series h",
    "seed funding",
    "seed round",
    "pre-seed",
    "bridge funding"
]

NEGATIVE_SIGNALS = [
    "analysis",
    "opinion",
    "report",
    "research",
    "forecast",
    "prediction",
    "trend",
    "why",
    "explained",
    "this week",
    "weekly roundup",
    "monthly roundup",
    "ecosystem",
    "market outlook",
    "startup fund",
    "venture fund",
    "capital fund",
    "fund launch",
    "launches fund",
    "fund manager",
    "top startups",
    "every startup",
    "all startups"
]

def calculate_score(article):
    score = 0
    title = article.title.lower()
    for signal in FUNDING_SIGNALS:
        if signal in title:
            score += 20

    for signal in NEGATIVE_SIGNALS:
        if signal in title:
            score -= 30

    return score

def filter_articles(articles):
    accepted = []
    rejected = []

    for article in articles:
        score = calculate_score(article)
        if score >= 20:
            accepted.append(article)
        else:
            rejected.append(article)

    print(
        f"\nPreFilter:"
        f" {len(accepted)} accepted"
        f" | {len(rejected)} rejected"
    )

    return accepted