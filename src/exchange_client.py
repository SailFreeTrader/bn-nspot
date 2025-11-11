import os
from ccxt import binance, bybit, bitget

class ExchangeClient:
    def __init__(self):
        proxy_url = os.getenv('HTTP_PROXY') or os.getenv('http_proxy') or 'http://127.0.0.1:1081'
        config = {
                'proxies': {
                    'http': proxy_url,
                    'https': proxy_url,
                },
                'timeout': 30000,
                'enableRateLimit': True,
                # 'verify': False,  # 跳过SSL验证
            }
        self.binance_exchange = binance(config)
        self.bybit_exchange = bybit(config)
        self.bitget_exchange = bitget(config)

    def fetch_binance_contract_varieties(self):
        markets = self.binance_exchange.load_markets()
        contract_varieties = {symbol: market for symbol, market in markets.items() if market['type'] == 'swap'}
        return contract_varieties

    def fetch_binance_spot_varieties(self):
        markets = self.binance_exchange.load_markets()
        spot_markets = {symbol: market for symbol, market in markets.items() if market['type'] == 'spot'}
        return spot_markets

    def fetch_binance_open_interest(self, symbol):
        oi_data = self.binance_exchange.fetchOpenInterest(symbol)
        return oi_data
    
    def fetch_bybit_open_interest(self, symbol):
        try:
            oi_data = self.bybit_exchange.fetchOpenInterest(symbol)
            return oi_data
        except Exception as e:
            return {"openInterestAmount": 0}
    def fetch_bitget_open_interest(self, symbol):
        try:
            oi_data = self.bitget_exchange.fetchOpenInterest(symbol)
            return oi_data
        except Exception as e:
            return {"openInterestAmount": 0}