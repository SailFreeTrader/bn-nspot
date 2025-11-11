# binance-pancakeswap-liquidity/binance-pancakeswap-liquidity/README.md

# Binance and PancakeSwap Liquidity Fetcher

This project is designed to fetch contract varieties from Binance, check for spot trading, and retrieve liquidity data from PancakeSwap. It also provides functionality to obtain market capitalization and circulating market capitalization for various tokens.

## Project Structure

```
binance-pancakeswap-liquidity
├── src
│   ├── main.py                # Entry point of the application
│   ├── binance_client.py      # Binance API client
│   ├── pancakeswap_client.py   # PancakeSwap API client
│   ├── marketcap.py           # Market capitalization functions
│   ├── models
│   │   ├── __init__.py        # Initializes models package
│   │   └── token.py           # Token model definition
│   └── utils.py               # Utility functions
├── tests
│   ├── test_binance.py        # Unit tests for BinanceClient
│   └── test_pancakeswap.py    # Unit tests for PancakeSwapClient
├── .env.example                # Example environment variables
├── .gitignore                  # Git ignore file
├── requirements.txt            # Project dependencies
├── pyproject.toml             # Project configuration
└── README.md                   # Project documentation
```

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/yourusername/binance-pancakeswap-liquidity.git
   cd binance-pancakeswap-liquidity
   ```

2. Create a virtual environment (optional but recommended):
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

To run the application, execute the following command:
```
python src/main.py
```

Make sure to set up your environment variables as specified in the `.env.example` file.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.