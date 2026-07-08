from recovery.article_recovery import (
    recover_article
)


def recover_articles(articles):

    recovered_articles = []

    total = len(articles)

    for index, article in enumerate(articles,start=1):
        print(f"[{index}/{total}] "f"Recovering: "
            f"{article.title}"
        )

        recovered = recover_article(
            article
        )

        if recovered:
            recovered_articles.append(
                recovered
            )

    return recovered_articles