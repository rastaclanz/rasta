import requests
import os

TOKEN = os.getenv("TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def get_trending_news():
    url = "https://newsapi.org/v2/top-headlines?country=id&apiKey=" + os.getenv("NEWS_API_KEY")
    response = requests.get(url)
    data = response.json()
    if data.get("status") == "ok":
        articles = data.get("articles", [])[:5]
        news_list = []
        for i, article in enumerate(articles, start=1):
            title = article.get("title", "Tanpa Judul")
            url = article.get("url", "")
            news_list.append(f"{i}. {title}\n{url}")
        return "\n\n".join(news_list)
    return "Gagal mengambil berita."

def send_message(text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": text}
    requests.post(url, data=payload)

if __name__ == "__main__":
    news = get_trending_news()
    send_message(news)
