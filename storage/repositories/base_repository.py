from psycopg2.extras import execute_values

class BaseRepository:
    @staticmethod
    def execute(connection, sql, params=None):
        """
        Execute INSERT, UPDATE, DELETE.
        """
        cursor = connection.cursor()
        try:
            cursor.execute(sql, params)
        finally:
            cursor.close()

    @staticmethod
    def execute_returning(connection, sql, params=None):
        """
        Execute query and return one row.
        Mainly used for:
            INSERT ... RETURNING id
        """
        cursor = connection.cursor()
        try:
            cursor.execute(sql, params)
            return cursor.fetchone()
        finally:
            cursor.close()

    @staticmethod
    def fetch_one(connection, sql, params=None):
        """
        Fetch one record.
        """
        cursor = connection.cursor()
        try:
            cursor.execute(sql, params)
            return cursor.fetchone()
        finally:
            cursor.close()

    @staticmethod
    def fetch_all(connection, sql, params=None):
        """
        Fetch multiple records.
        """
        cursor = connection.cursor()
        try:
            cursor.execute(sql, params)
            return cursor.fetchall()
        finally:
            cursor.close()

    @staticmethod
    def exists(connection, sql, params=None):
        """
        Returns True if record exists.
        """
        cursor = connection.cursor()
        try:
            cursor.execute(sql, params)
            return cursor.fetchone() is not None
        finally:
            cursor.close()

    @staticmethod
    def bulk_execute(connection, sql, rows):
        """
        Bulk INSERT / UPSERT using execute_values().
        """

        if not rows:
            return
        cursor = connection.cursor()
        try:
            execute_values(cursor, sql, rows)
        finally:
            cursor.close()
