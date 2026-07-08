from dataclasses import dataclass


@dataclass
class FundingEvent:

    startup_name: str

    funding_amount: str

    funding_stage: str

    investors: list

    valuation: str

    sector: str

    article_title: str

    source: str

    article_type: str

    article_category: str