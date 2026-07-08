from dataclasses import dataclass


@dataclass
class ArticleContent:
    title: str

    publisher_url: str

    source: str

    source_domain: str

    published_at: str

    recovery_score: float

    content: str
