from psycopg2.extras import Json
from storage.repositories.base_repository import BaseRepository


class FundingRepository:

    @staticmethod
    def bulk_save(connection, events):
        if not events:
            return

        sql = """
        INSERT INTO funding_rounds
        (
            startup_name,
            funding_amount,
            funding_stage,
            investors,
            article_url,
            article_time,
            sector,
            valuation,
            source,
            article_title,
            article_category,
            confidence_score
        )
        VALUES %s
        ON CONFLICT
        (
            startup_name,
            funding_stage,
            funding_amount
        )
        DO UPDATE SET
            investors = EXCLUDED.investors,
            article_url = EXCLUDED.article_url,
            sector = EXCLUDED.sector,
            valuation = EXCLUDED.valuation,
            source = EXCLUDED.source,
            article_title = EXCLUDED.article_title,
            article_category = EXCLUDED.article_category,
            confidence_score = EXCLUDED.confidence_score,
            updated_at = CURRENT_TIMESTAMP;
        """

        rows = [
            (
                event["startup_name"],
                event["funding_amount"],
                event["funding_stage"],
                Json(event["investors"]),
                event.get("article_url", ""),
                event.get("article_time"),
                event["sector"],
                event["valuation"],
                event["source"],
                event["article_title"],
                event["article_category"],
                event.get("confidence_score", 100),
            )
            for event in events
        ]

        BaseRepository.bulk_execute(connection, sql, rows)