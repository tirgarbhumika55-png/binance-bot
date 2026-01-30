# Binance Futures Order Bot

A professional CLI-based trading bot for Binance USDT-M Futures. This bot supports core order types (Market, Limit) as well as advanced strategies (Stop-Limit, OCO, TWAP, and Grid).

## Features
- **Core Orders**: Market and Limit orders.
- **Advanced Orders**:
  - **Stop-Limit**: Trigger a limit order when a stop price is hit.
  - **OCO (One-Cancels-the-Other)**: Simulates OCO by placing a Market entry followed by Take-Profit and Stop-Loss.
  - **TWAP (Time-Weighted Average Price)**: Splits large orders into smaller chunks over a defined period.
  - **Grid Strategy**: Automated buy-low/sell-high within a price range.
- **Robust Validation**: Input validation for symbols, quantities, and prices.
- **Structured Logging**: All actions and errors are logged to `bot.log`.

## Project Structure
```text
[project_root]/
│
├── /src/
│   ├── market_orders.py    # Market order logic
│   ├── limit_orders.py     # Limit order logic
│   ├── utils.py            # Logging, validation, and client setup
│   └── advanced/           # Advanced order types
│       ├── oco.py          # OCO strategy
│       ├── twap.py         # TWAP strategy
│       ├── stop_limit.py   # Stop-limit logic
│       └── grid_strategy.py # Grid trading logic
│
├── bot.log                 # Generated log file
├── report.pdf              # Project analysis (Convert from report.md)
├── README.md               # Documentation
└── requirements.txt        # Dependencies
```

## Setup Instructions

### 1. Prerequisites
- Python 3.8+
- Binance API Key and Secret (Futures enabled)

### 2. Installation
Clone the repository and install dependencies:
```bash
pip install -r requirements.txt
```

### 3. Configuration
Copy `.env.example` to `.env` and fill in your API credentials:
```bash
cp .env.example .env
```
Enable `USE_TESTNET=True` to test on the Binance Futures Testnet.

## Usage Guide

### Market Order
```bash
python src/market_orders.py BTCUSDT BUY 0.001
```

### Limit Order
```bash
python src/limit_orders.py BTCUSDT BUY 0.001 45000
```

### Advanced Orders

#### Stop-Limit
```bash
python src/advanced/stop_limit.py BTCUSDT BUY 0.001 46000 46100
```

#### OCO (Entry + TP/SL)
```bash
python src/advanced/oco.py BTCUSDT BUY 0.001 48000 44000
```

#### TWAP (Time-Weighted Average Price)
```bash
# Buy 0.01 BTC over 60 seconds split into 5 chunks
python src/advanced/twap.py BTCUSDT BUY 0.01 60 5
```

#### Grid Strategy
```bash
# Place 5 orders between 40000 and 45000
python src/advanced/grid_strategy.py BTCUSDT 0.001 40000 45000 5
```

## Logging
Check `bot.log` for a detailed history of all executions and errors.

## Disclaimer
This bot is for educational purposes. Trading involves significant risk. Use at your own risk.
