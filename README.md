# Binance Futures Testnet Trading Bot

A strictly typed, CLI-driven Python application to execute Market and Limit orders on the Binance Futures Testnet. Built with clean architecture separating the API execution layer from the user interface.

## Setup Steps
1. Clone the repository.
2. Create a virtual environment: `python -m venv venv`
3. Activate the environment and install dependencies: `pip install -r requirements.txt`
4. Create a `.env` file in the root directory with your testnet credentials:
   BINANCE_TESTNET_API_KEY=your_key
   BINANCE_TESTNET_SECRET=your_secret

## Examples
**Market Order:**
`python cli.py BTCUSDT BUY MARKET 0.005`

**Limit Order:**
`python cli.py BTCUSDT SELL LIMIT 0.005 --price 95000`

## Assumptions
* The user has a valid Binance Futures Testnet account.
* Inputs are validated strictly (e.g., stopping invalid order types before hitting the API).