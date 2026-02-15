from __future__ import annotations

from pathlib import Path
from typing import Iterable

import pandas as pd
import requests
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

from .config import APIConfig

BALLDONTLIE_BASE_URL = "https://api.balldontlie.io/v1"
NEWSAPI_BASE_URL = "https://newsapi.org/v2/everything"
X_RECENT_SEARCH_URL = "https://api.x.com/2/tweets/search/recent"


def load_historical_training_data(path: str | Path = "data/historical_mvp_features.csv") -> pd.DataFrame:
    return pd.read_csv(path)


def fetch_player_season_averages(config: APIConfig, season: int) -> pd.DataFrame:
    """Fetch season averages for all players from balldontlie."""
    headers = {"Authorization": config.balldontlie_key}
    rows: list[dict] = []
    cursor = None

    while True:
        params = {"season": season, "per_page": 100}
        if cursor:
            params["cursor"] = cursor

        response = requests.get(
            f"{BALLDONTLIE_BASE_URL}/season_averages", headers=headers, params=params, timeout=30
        )
        response.raise_for_status()
        payload = response.json()

        for item in payload.get("data", []):
            player = item.get("player", {})
            rows.append(
                {
                    "player": f"{player.get('first_name', '')} {player.get('last_name', '')}".strip(),
                    "gp": item.get("games_played", 0),
                    "pts": item.get("pts", 0.0),
                    "reb": item.get("reb", 0.0),
                    "ast": item.get("ast", 0.0),
                    "stl": item.get("stl", 0.0),
                    "blk": item.get("blk", 0.0),
                    "turnover": item.get("turnover", 0.0),
                    "fg_pct": item.get("fg_pct", 0.0),
                    "ft_pct": item.get("ft_pct", 0.0),
                }
            )

        cursor = payload.get("meta", {}).get("next_cursor")
        if not cursor:
            break

    return pd.DataFrame(rows)


def fetch_news_texts(config: APIConfig, season: int) -> list[str]:
    """Fetch live NBA MVP-related headlines when NEWS_API_KEY is configured."""
    if not config.newsapi_key:
        return []

    params = {
        "q": f"NBA MVP {season}",
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": 20,
        "apiKey": config.newsapi_key,
    }

    try:
        response = requests.get(NEWSAPI_BASE_URL, params=params, timeout=30)
        response.raise_for_status()
        articles = response.json().get("articles", [])
    except requests.RequestException:
        return []

    return [f"{a.get('title', '')} {a.get('description', '')}".strip() for a in articles if a]


def fetch_tweet_texts(config: APIConfig, season: int) -> list[str]:
    """Fetch live MVP-related tweets from X recent search when token is configured."""
    if not config.twitter_bearer_token:
        return []

    query = f'("NBA MVP {season}" OR "MVP race {season}") (NBA OR basketball) lang:en -is:retweet'
    params = {
        "query": query,
        "max_results": 25,
        "tweet.fields": "created_at,public_metrics,lang",
    }
    headers = {"Authorization": f"Bearer {config.twitter_bearer_token}"}

    try:
        response = requests.get(X_RECENT_SEARCH_URL, headers=headers, params=params, timeout=30)
        response.raise_for_status()
        data = response.json().get("data", [])
    except requests.RequestException:
        return []

    return [item.get("text", "").strip() for item in data if item.get("text")]


def attach_sentiment_features(df: pd.DataFrame, news_texts: Iterable[str], tweet_texts: Iterable[str]) -> pd.DataFrame:
    analyzer = SentimentIntensityAnalyzer()
    news_scores = [analyzer.polarity_scores(text)["compound"] for text in news_texts]
    tweet_scores = [analyzer.polarity_scores(text)["compound"] for text in tweet_texts]

    out = df.copy()
    out["news_sentiment"] = sum(news_scores) / max(len(news_scores), 1)
    out["tweet_sentiment"] = sum(tweet_scores) / max(len(tweet_scores), 1)
    out["news_items_used"] = len(news_scores)
    out["tweets_used"] = len(tweet_scores)
    return out


def add_proxy_advanced_metrics(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["ts_pct"] = ((out["fg_pct"] * 2) + out["ft_pct"]) / 3
    out["usg_pct"] = out["pts"] * 1.3 + out["ast"] * 0.7 - out["turnover"] * 0.6
    out["bpm"] = out["pts"] + out["reb"] * 0.7 + out["ast"] * 0.8 + out["stl"] * 1.2 + out["blk"] * 1.2
    out["vorp"] = out["bpm"] * 0.07
    out["on_off"] = out["bpm"] * 0.9
    out["wins"] = 45
    out["all_nba"] = 1
    return out
