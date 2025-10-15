# market_news_app.py
import streamlit as st
import feedparser
from newspaper import Article
from gensim.summarization import summarize

# List of RSS feeds or news websites
news_sources = {
    "Moneycontrol": "https://www.moneycontrol.com/rss/market-news.xml",
    "Economic Times": "https://economictimes.indiatimes.com/markets/rssfeeds/1977021501.cms",
    "Reuters Markets": "https://www.reutersagency.com/feed/?best-topics=markets",
    "Bloomberg": "https://www.bloomberg.com/feed/podcast/etf-report.xml",
    "CNBC": "https://www.cnbc.com/id/100003114/device/rss/rss.html"
}

st.title("📈 Stock Market News Aggregator")

st.sidebar.header("Settings")
num_articles = st.sidebar.slider("Number of articles per source", 1, 10, 5)

all_news = []

st.info("Fetching latest market news...")

for source_name, rss_url in news_sources.items():
    feed = feedparser.parse(rss_url)
    st.subheader(f"📰 {source_name}")
    
    count = 0
    for entry in feed.entries:
        if count >= num_articles:
            break
        try:
            url = entry.link
            article = Article(url)
            article.download()
            article.parse()
            text = article.text

            # Summarize using gensim
            summary = summarize(text, word_count=50)
            if not summary:
                summary = text[:200] + "..."  # fallback

            all_news.append({
                "source": source_name,
                "title": entry.title,
                "link": url,
                "summary": summary
            })

            st.markdown(f"**[{entry.title}]({url})**")
            st.write(summary)
            count += 1

        except Exception as e:
            st.warning(f"Failed to fetch article: {e}")
            continue

st.success("✅ News fetched and summarized!")
