from __future__ import annotations

from pathlib import Path

from .config import load_api_config
from .data import (
    add_proxy_advanced_metrics,
    attach_sentiment_features,
    fetch_news_texts,
    fetch_player_season_averages,
    fetch_tweet_texts,
    load_historical_training_data,
)
from .model import score_candidates, train_mvp_model


def run_pipeline(season: int, output_path: str | Path = "output/mvp_predictions.csv") -> Path:
    config = load_api_config()

    historical = load_historical_training_data()
    artifacts = train_mvp_model(historical)

    candidates = fetch_player_season_averages(config=config, season=season)
    candidates = candidates[candidates["gp"] >= 45].reset_index(drop=True)

    live_news = fetch_news_texts(config, season=season)
    live_tweets = fetch_tweet_texts(config, season=season)

    news_texts = live_news or ["dominant two-way performance", "leading contender in MVP race"]
    tweet_texts = live_tweets or ["MVP chants all night", "best player this season"]

    candidates = attach_sentiment_features(candidates, news_texts=news_texts, tweet_texts=tweet_texts)
    candidates = add_proxy_advanced_metrics(candidates)
    candidates["live_box_data"] = True
    candidates["live_news_data"] = bool(live_news)
    candidates["live_twitter_data"] = bool(live_tweets)

    scored = score_candidates(artifacts, candidates)

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    scored.to_csv(output, index=False)
    return output
