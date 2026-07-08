import os
from dotenv import load_dotenv
from psycopg2.pool import SimpleConnectionPool
load_dotenv()

class Database:
    _pool = None

    @classmethod
    def initialize(cls):
        if cls._pool is not None:
            return

        cls._pool = SimpleConnectionPool(
            minconn=int(os.getenv("DB_MIN_CONNECTIONS", 1)),
            maxconn=int(os.getenv("DB_MAX_CONNECTIONS", 10)),
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            database=os.getenv("DB_DATABASE"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"))

        print("PostgreSQL Connection Pool Created")

    @classmethod
    def get_connection(cls):
        if cls._pool is None:
            cls.initialize()
        return cls._pool.getconn()

    @classmethod
    def return_connection(cls, connection):
        if (cls._pool and connection):
            cls._pool.putconn(connection)

    @classmethod
    def close_pool(cls):
        if cls._pool:
            cls._pool.closeall()
            cls._pool = None
            print("PostgreSQL Connection Pool Closed")

