import trafilatura

from models.article_content import (
    ArticleContent
)


def fetch_article_content(
        recovered_article
):

    try:

        downloaded = (
            trafilatura.fetch_url(
                recovered_article.publisher_url
            )
        )

        if not downloaded:
            return None

        content = trafilatura.extract(
            downloaded
        )

        if not content:
            return None

        return ArticleContent(
            title=recovered_article.title,
            publisher_url=recovered_article.publisher_url,
            source=recovered_article.source,
            source_domain=recovered_article.source_domain,
            published_at=recovered_article.published_at,
            recovery_score=recovered_article.recovery_score,
            content=content
        )

    except Exception as e:

        print(
            f"Failed fetching "
            f"{recovered_article.publisher_url}"
        )

        print(e)

        return None