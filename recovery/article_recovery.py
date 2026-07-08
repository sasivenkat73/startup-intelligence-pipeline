from difflib import SequenceMatcher
import re
from models.recovered_article import RecoveredArticle
from utils.serper_search import search

MIN_RECOVERY_SCORE = 0.75

def calculate_similarity(
        rss_title: str,
        search_title: str
):
    return SequenceMatcher(
        None,
        rss_title.lower(),
        search_title.lower()
    ).ratio()

def build_query(article):
    title = re.sub(r"\s+-\s+[^-]+$", "", article.title)
    return (
        f'site:{article.source_domain} '
        f'"{title}"'
    )

def recover_article(article):
    try:

        query = build_query(article)

        search_results = search(query)
        organic_results = search_results.get(
            "organic",
            []
        )

        if not organic_results:
            return None

        best_result = organic_results[0]

        recovered_title = best_result.get(
            "title",
            ""
        )

        recovered_url = best_result.get(
            "link",
            ""
        )

        similarity_score = calculate_similarity(
            article.title,
            recovered_title
        )

        if similarity_score < MIN_RECOVERY_SCORE:
            return None

        return RecoveredArticle(
            title=article.title,
            publisher_url=recovered_url,
            source=article.source,
            source_domain=article.source_domain,
            published_at=article.published_at,
            recovery_score=similarity_score
        )

    except Exception as e:

        print(
            f"Recovery failed for "
            f"{article.title}"
        )

        print(e)

        return None