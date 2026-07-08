from psycopg2.extras import Json
from storage.repositories.base_repository import BaseRepository

class StartupRepository:

    @staticmethod
    def bulk_save(connection, events):
        if not events:
            return
        sql = """
        INSERT INTO startup_profiles
        (
            startup_name,
            sector,
            current_investment,
            investors,
            lead_investors
        )

        VALUES %s
        ON CONFLICT
        (
            startup_name
        )
        DO UPDATE SET
            investors =
                EXCLUDED.investors,
            lead_investors =
                EXCLUDED.lead_investors,
            sector =
                COALESCE(
                    startup_profiles.sector,
                    EXCLUDED.sector
                );
        """

        rows = []
        for event in events:
            investors = event.get("investors", [])
            rows.append(
                (
                    event["startup_name"],
                    event["sector"],
                    event["funding_amount"],
                    Json(investors),
                    Json(investors[:3])
                )
            )
        BaseRepository.bulk_execute(connection,sql,rows)
