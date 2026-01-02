import os
from dotenv import load_dotenv

load_dotenv()

# API Keys (Builder key is the same as API key, secret, passphrase)
POLYMARKET_API_KEY = os.getenv("POLYMARKET_API_KEY")
POLYMARKET_API_SECRET = os.getenv("POLYMARKET_API_SECRET")
POLYMARKET_API_PASSPHRASE = os.getenv("POLYMARKET_API_PASSPHRASE")
BUILDER_API_KEY = POLYMARKET_API_KEY  # Same as above
NEWS_API_KEY = os.getenv("NEWS_API_KEY")

# MongoDB
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
DB_NAME = "polymarketbot"

# Bot Settings
POLL_INTERVAL = 300  # seconds
LOGGING_MODE = True  # Set to False for live trading
RISK_LIMIT = 0.1  # Max position size as fraction of balance
ARBITRAGE_THRESHOLD = 0.01  # Min arbitrage spread
IMBALANCE_THRESHOLD = 0.2  # Min imbalance ratio

# Categories (empty for all)
TARGET_CATEGORIES = []