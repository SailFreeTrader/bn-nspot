import unittest
from src.binance_client import BinanceClient

class TestBinanceClient(unittest.TestCase):

    def setUp(self):
        self.client = BinanceClient()

    def test_fetch_contract_varieties(self):
        varieties = self.client.fetch_contract_varieties()
        self.assertIsInstance(varieties, list)
        self.assertGreater(len(varieties), 0)

    def test_check_spot_trading(self):
        varieties = self.client.fetch_contract_varieties()
        for variety in varieties:
            spot_trading = self.client.check_spot_trading(variety)
            self.assertIsInstance(spot_trading, bool)

if __name__ == '__main__':
    unittest.main()