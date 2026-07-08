FUNDING_KEYWORDS = [
    "raises",
    "raised",
    "funded",
    "seed",
    "series a",
    "series b",
    "series c",
    "investment",
    "venture capital",
    "secures",
    "bags",
    "secured",
    "bagged",
    "funded"
]


def is_funding_article(title):

    title = title.lower()

    return any(
        keyword in title
        for keyword in FUNDING_KEYWORDS
    )