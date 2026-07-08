import os

from psycopg2.pool import ThreadedConnectionPool
from dotenv import load_dotenv
load_dotenv()

class NeonConnection:
    _pool = None
    @classmethod
    def initialize(cls):

        if cls._pool is None:
            cls._pool = ThreadedConnectionPool(
                minconn=1,
                maxconn=5,
                host=os.getenv("NEON_DB_HOST"),
                port=os.getenv("NEON_DB_PORT"),
                database=os.getenv("NEON_DB_DATABASE"),
                user=os.getenv("NEON_DB_USER"),
                password=os.getenv("NEON_DB_PASSWORD"),
                sslmode="require"
            )

    @classmethod
    def get_connection(cls):
        if cls._pool is None:
            cls.initialize()

        return cls._pool.getconn()

    @classmethod
    def return_connection(cls, connection):
        cls._pool.putconn(connection)

    @classmethod
    def close_pool(cls):

        if cls._pool:
            cls._pool.closeall()
