from psycopg2.extras import execute_values, Json
from sync.sync_repository import SyncRepository
from sync.sync_config import SYNC_TABLES
import json


class SyncEngine:

    @staticmethod
    def sync_table(local_connection, neon_connection, config):

        rows = SyncRepository.fetch_unsynced_rows(local_connection, config["table"], config["sync_columns"])

        if not rows:
            print(f"{config['table']}: Nothing to sync.")
            return []

        ids = [row[0] for row in rows]
        values = []
        json_columns = {"investors", "lead_investors"}
        for row in rows:
            row = list(row[1:])
            for col in json_columns:
                if col in config["sync_columns"]:
                    idx = config["sync_columns"].index(col)
                    if isinstance(row[idx], list):
                        row[idx] = Json(row[idx])  # 👈 KEY FIX

            values.append(tuple(row))

        columns = ", ".join(config["sync_columns"])
        conflict_columns = ", ".join(config["conflict_columns"])
        update_columns = []
        for column in config["sync_columns"]:
            if column not in config["conflict_columns"]:
                update_columns.append(f"{column}=EXCLUDED.{column}")
        update_clause = ", ".join(update_columns)
        sql = f"""
        INSERT INTO {config["table"]}
        (
            {columns}
        )
        VALUES %s
        ON CONFLICT
        (
            {conflict_columns}
        )
        DO UPDATE
        SET
        {update_clause};
        """
        neon_cursor = neon_connection.cursor()
        execute_values(neon_cursor, sql, values, page_size=100)
        neon_cursor.close()
        print(f"{config['table']} -> {len(values)} rows uploaded.")
        return ids

    @staticmethod
    def sync_all(local_connection, neon_connection):
        synced = {}
        for config in SYNC_TABLES:
            ids = SyncEngine.sync_table(local_connection, neon_connection, config)
            synced[config["table"]] = ids

        return synced
