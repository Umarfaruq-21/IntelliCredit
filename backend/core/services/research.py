import requests
from textblob import TextBlob

API_KEY = "your_news_api_key"  # get from newsapi.org

def get_news(company):
    url = f"https://newsapi.org/v2/everything?q={company}&apiKey={API_KEY}"
    
    response = requests.get(url).json()

    articles = response.get("articles", [])

    headlines = [a["title"] for a in articles[:5]]

    return headlines


def analyze_sentiment(headlines):
    score = 0

    for h in headlines:
        sentiment = TextBlob(h).sentiment.polarity
        score += sentiment

    return score