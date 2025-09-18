
# StockShortAI

StockShortAI is an AI-assisted trading research framework designed to find **short-selling opportunities** based on:
- **News/Sentiment** (word affairs, earnings warnings, bad PR)
- **Technical signals** (bearish patterns, EMA crossdowns, RSI overbought, etc.)
- **Risk controls** (position sizing, stop-loss/take-profit)

> ⚠️ For educational/research use only. Not financial advice.

---

## Quickstart

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env

# backtest a symbol shorting strategy
python -m src.main --mode backtest --symbol AAPL --start 2024-01-01 --end 2024-06-01
```
