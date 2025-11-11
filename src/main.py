from exchange_client import ExchangeClient
from marketcap import MarketCapFetcher  
from utils import clean_token_name
import asyncio
import pandas as pd
import time
async def main():
    # Initialize clients
    exchange_client = ExchangeClient()
    market_cap_fetcher = MarketCapFetcher()
    contract_varieties = exchange_client.fetch_binance_contract_varieties()

    spot_varieties = exchange_client.fetch_binance_spot_varieties()

    pairs = []
    for contract_key, contract_value in contract_varieties.items():
        contract_base = contract_value["base"]
        is_in = False
        for spot_key, spot_value in spot_varieties.items():
            spot_base = spot_value["base"]
            if spot_base == contract_base or "1000"+spot_base == contract_base or "1000000"+spot_base == contract_base:
                is_in = True
                break
        if not is_in and contract_value["active"] == True:
            pairs.append(contract_key)

    data_frame = []
    i = 0
    for p in pairs:
        token_name = clean_token_name(p)
        time.sleep(2)  # To avoid hitting rate limits
        market_cap = market_cap_fetcher.get_coin_info(token_name)
        if market_cap is None:
            continue
        binance_open_interest = exchange_client.fetch_binance_open_interest(p)
        bybit_open_interest = exchange_client.fetch_bybit_open_interest(p)
        bitget_open_interest = exchange_client.fetch_bitget_open_interest(p)

        binance_open_interest = binance_open_interest["openInterestAmount"]
        bybit_open_interest = bybit_open_interest["openInterestAmount"]
        bitget_open_interest = bitget_open_interest["openInterestAmount"]
        price = market_cap["price"]
        total_open_interest_usd = (binance_open_interest + bybit_open_interest + bitget_open_interest) * price
        circulating_supply = market_cap["circulating_supply"]
        circulating_supply_usd =  circulating_supply * price 
        data = {
            "symbol": p,
            "binance_open_interest": binance_open_interest,
            "bybit_open_interest": bybit_open_interest,
            "bitget_open_interest": bitget_open_interest,
            "price": price,
            "total_open_interest_usd": total_open_interest_usd,
            "market_cap": market_cap["market_cap"],
            "open_interest_to_circulating_supply_ratio": format(total_open_interest_usd / circulating_supply_usd, ".2%") if circulating_supply_usd else None,
            "circulating_supply": circulating_supply,
            "total_supply": market_cap["total_supply"],   
        }
        data_frame.append(data)

    df = pd.DataFrame(data_frame)
    df.to_csv("open_interest_report.csv", index=False)

if __name__ == "__main__":
    asyncio.run(main())