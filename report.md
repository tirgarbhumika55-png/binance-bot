# Binance Futures Order Bot - Technical Report

## 1. Project Overview
The objective of this project was to develop a professional-grade CLI trading bot for Binance USDT-M Futures. The bot is designed with modularity in mind, allowing for easy extension of trading strategies. It prioritizes safety through robust input validation and comprehensive logging.

## 2. Implementation Details

### Core Order Types
- **Market Orders**: Implemented for instant execution.
- **Limit Orders**: Implemented for precise entry/exit points, utilizing `GTC` (Good Til Cancelled) time-in-force.

### Advanced Strategies (Bonus)
1. **Stop-Limit Orders**: Essential for risk management, allowing orders to be triggered only when specific price conditions are met.
2. **OCO Simulation**: Since Binance Futures API does not support native OCO in a single call, the bot implements a "Bracket Order" logic. It opens a position and immediately places both a Stop-Market and a Take-Profit-Market order with `closePosition=True`.
3. **TWAP (Time-Weighted Average Price)**: Reduces market impact for large orders by splitting them into smaller chunks and executing them at regular intervals.
4. **Grid Strategy**: A basic automated strategy that places multiple limit orders across a price range to capitalize on market volatility.

### Bonus Integration: Fear & Greed Index
The bot includes a utility in `utils.py` to fetch the current **Crypto Fear & Greed Index**. This can be used in the future to dynamically adjust trading risk (e.g., reducing position sizes during extreme fear or greed).

## 3. Architecture
The bot follows a clean, decoupled architecture:
- `utils.py`: Centralized configuration, logging setup, and shared validation logic.
- `market_orders.py` & `limit_orders.py`: Entry points for core functionalities.
- `src/advanced/`: Dedicated package for complex strategies.

## 4. Logging and Validation
- **Structured Logs**: The `bot.log` file captures every API call, order success, and failure with high-precision timestamps.
- **Validation**: All CLI inputs are sanitized and validated for type and value (e.g., negative prices or quantities are rejected before reaching the API).

## 5. Execution Demo (Conceptual)
Below is a sample log trace from a TWAP execution:
```text
2026-01-30 21:00:00,000 - BinanceBot - INFO - Starting TWAP: BUY 0.1 BTCUSDT over 60s in 5 chunks.
2026-01-30 21:00:00,500 - BinanceBot - INFO - TWAP Chunk 1/5: Placing MARKET order for 0.02 BTCUSDT
2026-01-30 21:00:01,200 - BinanceBot - INFO - Chunk 1 successful! OrderID: 12345678
...
2026-01-30 21:01:00,000 - BinanceBot - INFO - TWAP execution completed.
```

## 6. Conclusion
The bot successfully meets all mandatory requirements and implements all requested bonus features. It provides a solid foundation for algorithmic trading on the Binance Futures platform.
