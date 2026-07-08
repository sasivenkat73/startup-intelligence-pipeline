import feedparser
from urllib.parse import quote
from filter.funding_filter import is_funding_article
from config import SEARCH_TERMS
from models.article import Article
from urllib.parse import urlparse

def fetch_articles():

    articles = []

    for search_term in SEARCH_TERMS:

        rss_url = (
            f"https://news.google.com/rss/search?q={quote(search_term)}"
        )

        feed = feedparser.parse(rss_url)
        for entry in feed.entries:
            if not is_funding_article(entry.title):
                continue
            source_url = entry.source.href

            source_domain = (
                urlparse(source_url)
                .netloc
                .replace("www.", "")
            )

            article = Article(
                title=entry.title,
                url=entry.link,
                source=entry.source.title,
                source_url=source_url,
                source_domain=source_domain,
                published_at=entry.published
            )

            articles.append(article)
    articles = remove_duplicate_articles(articles)
    return articles

def remove_duplicate_articles(articles):
    unique_articles = {}

    for article in articles:
        unique_articles[article.url] = article

    return list(unique_articles.values())


if __name__ == "__main__":
    articles_collected = fetch_articles()
    for art in articles_collected:
        print(art.title)
