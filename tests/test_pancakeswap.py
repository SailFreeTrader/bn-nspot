import unittest
from src.pancakeswap_client import PancakeSwapClient

class TestPancakeSwapClient(unittest.TestCase):

    def setUp(self):
        self.client = PancakeSwapClient()

    def test_get_liquidity(self):
        token_address = "0x...your_token_address_here..."
        liquidity = self.client.get_liquidity(token_address)
        self.assertIsInstance(liquidity, float)
        self.assertGreaterEqual(liquidity, 0)

    def test_get_market_cap(self):
        token_address = "0x...your_token_address_here..."
        market_cap = self.client.get_market_cap(token_address)
        self.assertIsInstance(market_cap, float)
        self.assertGreaterEqual(market_cap, 0)

    def test_get_circulating_supply(self):
        token_address = "0x...your_token_address_here..."
        circulating_supply = self.client.get_circulating_supply(token_address)
        self.assertIsInstance(circulating_supply, float)
        self.assertGreaterEqual(circulating_supply, 0)

if __name__ == '__main__':
    unittest.main()