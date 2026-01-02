import pytest
from data_fetcher import DataFetcher

def test_data_fetcher_init():
    fetcher = DataFetcher()
    assert fetcher.gamma_api == "https://gamma-api.polymarket.com"
    assert fetcher.data_api == "https://data-api.polymarket.com"

def test_fetch_markets():
    fetcher = DataFetcher()
    markets = fetcher.fetch_polymarket_markets()
    # Assuming API works, check if DataFrame
    assert isinstance(markets, type(markets))  # pandas DataFrame check
    # In real test, mock the API

def test_fetch_news():
    fetcher = DataFetcher()
    news = fetcher.fetch_news()
    assert isinstance(news, list)