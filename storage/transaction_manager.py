from contextlib import contextmanager
from storage.db import Database

@contextmanager
def transaction():
    connection = Database.get_connection()
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        Database.return_connection(connection)

