from dataclasses import dataclass


@dataclass
class Article:

    title: str

    url: str

    source: str

    source_url: str

    source_domain: str

    published_at: str