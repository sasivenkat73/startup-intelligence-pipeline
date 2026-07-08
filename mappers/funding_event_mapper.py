from models.funding_event import (
    FundingEvent
)


def map_to_funding_event(event):

    return FundingEvent(

        startup_name=event.get(
            "startup_name",
            ""
        ),

        funding_amount=event.get(
            "funding_amount",
            ""
        ),

        funding_stage=event.get(
            "funding_stage",
            ""
        ),

        investors=event.get(
            "investors",
            []
        ),

        valuation=event.get(
            "valuation",
            ""
        ),

        sector=event.get(
            "sector",
            ""
        ),

        article_title=event.get(
            "article_title",
            ""
        ),

        source=event.get(
            "source",
            ""
        ),

        article_type=event.get(
            "article_type",
            ""
        ),

        article_category=event.get(
            "article_category",
            ""
        )
    )