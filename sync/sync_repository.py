from psycopg2.extras import execute_values


class SyncRepository:
    @staticmethod
    def fetch_unsynced_rows(connection, table_name, sync_columns):
        cursor = connection.cursor()
        columns = ", ".join(sync_columns)
        sql = f"""
        SELECT
            id,
            {columns}
        FROM {table_name}
        WHERE
            synced_at IS NULL
            OR
            updated_at > synced_at
        ORDER BY id;
        """

        cursor.execute(sql)
        rows = cursor.fetchall()
        cursor.close()
        return rows

    @staticmethod
    def mark_rows_synced(connection, table_name, primary_key, ids):
        if not ids:
            return

        cursor = connection.cursor()
        sql = f"""
        UPDATE {table_name}
        SET synced_at = CURRENT_TIMESTAMP
        WHERE {primary_key} = ANY(%s);
        """
        cursor.execute(sql, (ids,))
        cursor.close()
