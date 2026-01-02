import asyncio
import time
from data_fetcher import DataFetcher
from analyzer import Analyzer
from predictor import Predictor
from trader import Trader
from logger import Logger
from config import POLL_INTERVAL

async def main_loop():
    fetcher = DataFetcher()
    analyzer = Analyzer()
    predictor = Predictor()
    trader = Trader()
    logger = Logger()

    while True:
        # Fetch data
        markets_df = fetcher.fetch_polymarket_markets()
        news = fetcher.fetch_news()

        # Analyze
        arbitrage_ops = analyzer.detect_arbitrage(markets_df)

        # Predict and trade
        for op in arbitrage_ops:
            prediction = predictor.predict_probability([op["spread"], 0])  # Example features
            if prediction > 0.6:  # Threshold
                # For arbitrage, place sells
                trader.place_order(op["market_id"] + "_yes", "sell", 1, op["yes_price"])
                trader.place_order(op["market_id"] + "_no", "sell", 1, op["no_price"])
                logger.log_action("arbitrage_trade", op)

        # Log data
        if not markets_df.empty:
            logger.store_trade_data(markets_df.to_dict("records"))

        await asyncio.sleep(POLL_INTERVAL)

if __name__ == "__main__":
    asyncio.run(main_loop())