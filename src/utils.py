def fetch_json(url):
    import requests
    response = requests.get(url)
    response.raise_for_status()
    return response.json()

def format_token_data(token_data):
    return {
        'symbol': token_data.get('symbol'),
        'name': token_data.get('name'),
        'liquidity': token_data.get('liquidity'),
        'market_cap': token_data.get('market_cap'),
        'circulating_supply': token_data.get('circulating_supply'),
    }

def clean_token_name(symbol: str) -> str:
    # 1. 取出主币名称（去掉 /USDT:USDT 之类的后缀）
    token = symbol.split("/")[0]
    
    # 2. 替换掉名称中包含的 "1000" 和 "1000000"
    token = token.replace("1000", "").replace("1000000", "")
    
    # 3. 去掉多余空格
    return token.strip()