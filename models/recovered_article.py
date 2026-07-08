from dataclasses import dataclass


@dataclass
class RecoveredArticle:

    title: str

    publisher_url: str

    source: str

    source_domain: str

    published_at: str

    recovery_score: float