import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from config import DB_NAME
from pymongo import MongoClient
from config import MONGO_URI

class Predictor:
    def __init__(self):
        self.client = MongoClient(MONGO_URI)
        self.db = self.client[DB_NAME]
        self.model = LinearRegression()

    def train_model(self, historical_data):
        """Train ML model on historical data."""
        if historical_data.empty:
            return
        X = historical_data[["volume", "imbalance"]]
        y = historical_data["outcome"]  # Assume binary outcome
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
        self.model.fit(X_train, y_train)
        score = self.model.score(X_test, y_test)
        print(f"Model accuracy: {score}")

    def predict_probability(self, features):
        """Predict probability for a market."""
        if not hasattr(self.model, "coef_"):
            return 0.5  # Default
        return self.model.predict([features])[0]

    def load_historical_data(self):
        """Load data from MongoDB for training."""
        trades = list(self.db.trades.find())
        return pd.DataFrame(trades)