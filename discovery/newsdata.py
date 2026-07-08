import os
import requests

from filter.funding_filter import is_funding_article
from models.article import Article
from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("NEWSDATA_API_KEY")


def fetch_newsdata_articles():


    articles=[]
    try:
        url = (
            f"https://newsdata.io/api/1/news?"
            f"apikey={API_KEY}"
            f"&q=startup funding"
            f"&language=en"
        )

        response = requests.get(url)

        data = response.json()
    except:Exception


    for item in data.get("results", []):
        title = item.get("title", "")

        if not is_funding_article(title):
            continue

        article = Article(
            title=item.get("title", ""),
            url=item.get("link", ""),
            source=item.get("source_name", ""),
            source_url=item.get("source_url", ""),
            published_at=item.get("pubDate", "")
        )

        articles.append(article)

    return articles

if __name__=="__main__":
    articles = fetch_newsdata_articles()

    print(f"Found {len(articles)} articles")

    for article in articles[:20]:
        print(article.title)
        print(article.url)
        print("-" * 50)