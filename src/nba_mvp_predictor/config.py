from dataclasses import dataclass
import os


@dataclass(frozen=True)
class APIConfig:
    balldontlie_key: str
    newsapi_key: str | None = None
    twitter_bearer_token: str | None = None


DEFAULT_BALLDONTLIE_KEY = "be744e79-398a-42fb-9cf7-2aeb847f3794"


def load_api_config() -> APIConfig:
    """Load keys from environment with the provided key as default fallback."""
    return APIConfig(
        balldontlie_key=os.getenv("BALLDONTLIE_API_KEY", DEFAULT_BALLDONTLIE_KEY),
        newsapi_key=os.getenv("NEWS_API_KEY"),
        twitter_bearer_token=os.getenv("TWITTER_BEARER_TOKEN"),
    )
