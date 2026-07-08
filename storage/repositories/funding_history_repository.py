from psycopg2.extras import Json
from storage.repositories.base_repository import BaseRepository

class FundingHistoryRepository:

    @staticmethod
    def bulk_save(connection, events):
        if not events:
            return
        sql = """
        INSERT INTO startup_funding_history
        (
            startup_name,
            funding_stage,
            funding_amount,
            investors,
            funding_date,
            source_url
        )
        VALUES %s
    
        ON CONFLICT
        (
            startup_name,
            funding_stage,
            funding_amount
        )
        DO NOTHING;
        """
        rows = []
        for event in events:
            rows.append((
                event["startup_name"], event["funding_stage"], event["funding_amount"], Json(event["investors"]),
                event.get("article_time"), event.get("article_url", "")))
        BaseRepository.bulk_execute(connection, sql, rows)
        return len(rows)
