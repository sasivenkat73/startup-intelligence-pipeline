from fetchers.article_fetcher import (
    fetch_article_content
)


def fetch_articles(
        recovered_articles
):

    article_contents = []

    total = len(recovered_articles)

    for index, article in enumerate(
            recovered_articles,
            start=1
    ):

        print(
            f"[{index}/{total}] "
            f"Fetching article {article.title}"
        )

        content = fetch_article_content(
            article
        )

        if content:
            article_contents.append(
                content
            )

    return article_contents