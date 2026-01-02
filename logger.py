from pymongo import MongoClient
from datetime import datetime
from config import MONGO_URI, DB_NAME

class Logger:
    def __init__(self):
        self.client = MongoClient(MONGO_URI)
        self.db = self.client[DB_NAME]

    def log_action(self, action_type, details):
        """Log action to MongoDB."""
        log_entry = {
            "timestamp": datetime.utcnow(),
            "action": action_type,
            "details": details
        }
        self.db.logs.insert_one(log_entry)

    def get_logs(self, limit=100):
        """Retrieve recent logs."""
        return list(self.db.logs.find().sort("timestamp", -1).limit(limit))

    def store_trade_data(self, trade_data):
        """Store historical trade data."""
        self.db.trades.insert_many(trade_data)