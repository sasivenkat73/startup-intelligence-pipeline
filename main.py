import json
from discovery.google_news import fetch_articles
from filter.article_pre_filter import (filter_articles)
from recovery.recovery_service import recover_articles
from fetchers.fetcher_service import fetch_articles as fetch_contents
from utils.batch_utils import (create_batches)
from extractors.llm_extractor import (extract_batch_events)
from normalizers.funding_normalizer import (normalize_events)
from validators.funding_validator import (validate_events)
from deduplication.dedupe_service import (dedupe_events)
from storage.persistence_service import PersistenceService
from utils.logger import logger
MAX_ARTICLES = 10
BATCH_SIZE = 3


def main():
    all_events = []
    articles = fetch_articles()
    logger.info(f"\nDiscovered {len(articles)} articles")
    filtered_articles = (filter_articles(articles))
    to_recover = (filtered_articles[:MAX_ARTICLES])
    recovered_articles = (recover_articles(to_recover))
    contents = (fetch_contents(recovered_articles))
    logger.info(f"\nFetched content for {len(contents)} articles")
    batches = create_batches(contents, batch_size=BATCH_SIZE)
    total_batches = len(batches)
    for batch_index, batch in enumerate(batches, start=1):
        print()
        print("=" * 100)
        logger.info(f"Processing Batch "
              f"{batch_index}/{total_batches}")
        batch_results = (extract_batch_events(batch))
        if not batch_results:
            logger.warning("No results returned from Gemini.")
            continue

        for article_result in batch_results:
            article_index = (article_result.get("article_id"))
            events = (article_result.get("events", []))
            if (article_index is None or article_index >= len(batch)):
                continue
            article = batch[article_index]
            for event in events:
                if not event.get("article_title"):
                    event["article_title"] = article.title
            print()
            logger.info(f"Article: "
                  f"{article.title}")
            if not events:
                logger.warning("No funding events found.")
                continue
            normalized_events = (normalize_events(events))
            validation_results = (validate_events(normalized_events, article.content))
            for result in validation_results:
                print()
                print(json.dumps(result.event, indent=4, ensure_ascii=False))
                logger.info(f"Score: "
                      f"{result.score}")
                logger.info(f"Valid: "
                      f"{result.is_valid}")
                logger.info(f"Reasons: "
                      f"{result.reasons}")
                print("-" * 100)
                if result.is_valid:
                    all_events.append(result.event)

    print()
    logger.info(f"Before dedupe:"
          f" {len(all_events)} events")

    all_events = dedupe_events(all_events)
    PersistenceService.save_events(all_events)

    print("=" * 100)

if __name__ == "__main__":
    main()
