import pandas as pd
from config import ARBITRAGE_THRESHOLD, IMBALANCE_THRESHOLD

class Analyzer:
    @staticmethod
    def detect_arbitrage(markets_df):
        """Detect arbitrage opportunities where YES + NO > 1 + threshold."""
        opportunities = []
        for _, market in markets_df.iterrows():
            if "tokens" in market:
                tokens = market["tokens"]
                if len(tokens) == 2:
                    yes_price = tokens[0].get("price", 0)
                    no_price = tokens[1].get("price", 0)
                    total = yes_price + no_price
                    if total > 1 + ARBITRAGE_THRESHOLD:
                        opportunities.append({
                            "market_id": market["condition_id"],
                            "yes_price": yes_price,
                            "no_price": no_price,
                            "spread": total - 1,
                            "action": "sell_both"
                        })
        return opportunities

    @staticmethod
    def detect_imbalances(order_book):
        """Detect order book imbalances."""
        bids = order_book.get("bids", [])
        asks = order_book.get("asks", [])
        if not bids or not asks:
            return {}
        bid_volume = sum(float(b["size"]) for b in bids)
        ask_volume = sum(float(a["size"]) for a in asks)
        total_volume = bid_volume + ask_volume
        if total_volume == 0:
            return {}
        imbalance_ratio = (bid_volume - ask_volume) / total_volume
        if abs(imbalance_ratio) > IMBALANCE_THRESHOLD:
            return {
                "imbalance": imbalance_ratio,
                "direction": "buy" if imbalance_ratio > 0 else "sell"
            }
        return {}

    @staticmethod
    def analyze_historical_trades(trades_df):
        """Basic analysis of historical trades."""
        if trades_df.empty:
            return {}
        avg_price = trades_df["price"].mean()
        volume = trades_df["size"].sum()
        return {"avg_price": avg_price, "total_volume": volume}