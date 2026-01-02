from py_clob_client.client import ClobClient, ApiCreds
from config import POLYMARKET_API_KEY, POLYMARKET_API_SECRET, POLYMARKET_API_PASSPHRASE, LOGGING_MODE, RISK_LIMIT

class Trader:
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

    def place_order(self, token_id, side, size, price):
        """Place a limit order."""
        if LOGGING_MODE:
            print(f"LOG: Would place {side} order for {size} at {price} on {token_id}")
            return {"logged": True}
        if not self.client:
            return {"error": "No API credentials"}
        try:
            order = self.client.create_order({
                "token_id": token_id,
                "side": side,
                "size": size,
                "price": price
            })
            return order
        except Exception as e:
            return {"error": str(e)}

    def check_balance(self):
        """Check account balance."""
        if not self.client:
            return 0
        try:
            balance = self.client.get_balance()
            return balance
        except Exception as e:
            print(f"Error checking balance: {e}")
            return 0