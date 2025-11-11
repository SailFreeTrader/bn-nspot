import requests
import os
import json 
import time

class MarketCapFetcher:
    def __init__(self):
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        self.cache_file = os.path.join(BASE_DIR, "coin_gecko_cache.json")

    def load_cache(self):
        """加载或初始化本地缓存"""
        if os.path.exists(self.cache_file):
            with open(self.cache_file, "r", encoding="utf-8") as f:
                return json.load(f)
        else:
            return {}


    def get_gecko_id(self, symbol):
        """根据Binance币种自动匹配CoinGecko ID，使用本地缓存提高效率"""
        cache = self.load_cache()
        if symbol in cache:
            return cache[symbol]  # 命中缓存

    def get_coin_info(self, symbol):
        is_get = False
        retry_times = 0
        result = None
        while is_get == False:
            try:
                result = self.get_coin_supply_info(symbol)
                break
            except Exception as e:
                print(f"获取 {symbol} 信息失败: {e}，即将休息60秒后重试...")
                time.sleep(60)  # 休息60秒，重新请求
                retry_times += 1
                if retry_times >= 2:
                    print(f"多次重试后仍未能获取 {symbol} 信息，跳过该币种。")
                    break
        return result

    def get_coin_supply_info(self, symbol="bitcoin", vs_currency="usd"):
        """根据Binance符号获取CoinGecko的市值、价格等"""
        gecko_id = self.get_gecko_id(symbol)
        if not gecko_id:
            print(f"❌ 未找到 {symbol} 对应的 CoinGecko ID")
            return None
    
        url = f"https://api.coingecko.com/api/v3/coins/markets"
        params = {
            "vs_currency": vs_currency,
            "ids": gecko_id,
        }
        resp = requests.get(url, params=params, timeout=10)
        data = resp.json()
        if not data:
            print("未找到数据:", gecko_id)
            return None

        info = data[0]
        price = info.get("current_price")
        market_cap = info.get("market_cap")
        circulating = info.get("circulating_supply")
        total_supply = info.get("total_supply")

        print(f"{info.get('name')}（{gecko_id}）:")
        print(f"  当前价格: ${price}")
        print(f"  市值 (Market Cap): ${market_cap}")
        print(f"  流通供应量 (Circulating Supply): {circulating}")
        print(f"  总供应量 (Total Supply): {total_supply}")

        return {
            "price": price,
            "market_cap": market_cap,
            "circulating_supply": circulating,
            "total_supply": total_supply,
        }
