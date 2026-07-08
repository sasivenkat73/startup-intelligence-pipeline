from discovery.google_news import fetch_articles

def get_candidate_articles():
    articles = []
    google_articles = fetch_articles()
    articles.extend(google_articles)

    return articles