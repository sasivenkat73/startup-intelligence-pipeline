from storage.db import Database
from sync.neon_connection import NeonConnection
from sync.sync_engine import SyncEngine
from sync.sync_config import SYNC_TABLES
from sync.sync_repository import SyncRepository

def main():
    local_connection = None
    neon_connection = None
    try:
        local_connection = (Database.get_connection())
        neon_connection = (NeonConnection.get_connection())
        synced_rows = SyncEngine.sync_all(local_connection, neon_connection)
        neon_connection.commit()
        total = 0

        for table in SYNC_TABLES:
            ids = synced_rows.get(table["table"], [])
            if not ids:
                continue

            SyncRepository.mark_rows_synced(local_connection, table["table"], table["primary_key"], ids)
            total += len(ids)

        local_connection.commit()
        print()
        print("=" * 60)
        print("Synchronization Completed Successfully")
        print(f"Rows Synced : {total}")
        print("=" * 60)

    except Exception as e:
        if neon_connection:
            neon_connection.rollback()

        if local_connection:
            local_connection.rollback()

        print()
        print("=" * 60)
        print("Synchronization Failed")
        print(e)
        print("=" * 60)

    finally:
        if local_connection:
            Database.return_connection(local_connection)

        if neon_connection:
            NeonConnection.return_connection(neon_connection)

if __name__ == "__main__":
    main()
