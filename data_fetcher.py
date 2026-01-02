import requests
import pandas as pd
from py_clob_client.client import ClobClient, ApiCreds
from config import POLYMARKET_API_KEY, POLYMARKET_API_SECRET, POLYMARKET_API_PASSPHRASE, NEWS_API_KEY

class DataFetcher:
    def __init__(self):
        self.client = None
        if POLYMARKET_API_KEY and POLYMARKET_API_SECRET and POLYMARKET_API_PASSPHRASE:
            creds = ApiCreds(
                api_key=POLYMARKET_API_KEY,
                api_secret=POLYMARKET_API_SECRET,
                api_passphrase=POLYMARKET_API_PASSPHRASE
            )
            self.client = ClobClient(
                "https://clob.polymarket.com",
                key="polygon",
                creds=creds
            )
        self.gamma_api = "https://gamma-api.polymarket.com"
        self.data_api = "https://data-api.polymarket.com"

    def fetch_polymarket_markets(self):
        """Fetch active markets from Polymarket gamma API."""
        try:
            response = requests.get(f"{self.gamma_api}/markets?active=true")
            response.raise_for_status()
            markets = response.json()
            return pd.DataFrame(markets.get("data", []))
        except Exception as e:
            print(f"Error fetching markets: {e}")
            return pd.DataFrame()

    def fetch_market_trades(self, market_id):
        """Fetch historical trades for a market from data API."""
        try:
            response = requests.get(f"{self.data_api}/markets/{market_id}/trades")
            response.raise_for_status()
            trades = response.json()
            return pd.DataFrame(trades.get("data", []))
        except Exception as e:
            print(f"Error fetching trades: {e}")
            return pd.DataFrame()

    def fetch_order_book(self, token_id):
        """Fetch order book for a token."""
        try:
            book = self.client.get_order_book(token_id)
            return book
        except Exception as e:
            print(f"Error fetching order book: {e}")
            return {}

    def fetch_news(self, query="polymarket OR prediction market", days=1):
        """Fetch news articles."""
        if not NEWS_API_KEY:
            return []
        url = f"https://newsapi.org/v2/everything?q={query}&from={pd.Timestamp.now().date() - pd.Timedelta(days=days)}&sortBy=publishedAt&apiKey={NEWS_API_KEY}"
        try:
            response = requests.get(url)
            return response.json().get("articles", [])
        except Exception as e:
            print(f"Error fetching news: {e}")
            return []
            response = requests.get(url)
            return response.json().get("articles", [])
        except Exception as e:
            print(f"Error fetching news: {e}")
            return []