from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    # Supabase
    supabase_url: str = ""
    supabase_key: str = ""

    # APIs
    etherscan_api_key: str = ""
    goplus_base_url: str = "https://api.gopluslabs.io"
    coingecko_api_key: str = ""

    # Optional APIs
    certik_api_key: str = ""
    github_token: str = ""

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    return Settings()
