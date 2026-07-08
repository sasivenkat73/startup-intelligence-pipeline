from storage.transaction_manager import transaction
from storage.repositories.funding_repository import FundingRepository
from storage.repositories.startup_repository import StartupRepository
from storage.repositories.funding_history_repository import FundingHistoryRepository
from utils.logger import logger


class PersistenceService:

    @staticmethod
    def save_events(events):
        if not events:
            return

        with transaction() as connection:
            FundingRepository.bulk_save(connection, events)
            StartupRepository.bulk_save(connection, events)
            FundingHistoryRepository.bulk_save(connection, events)
        logger.info(f"Persisted {len(events)} events.")
