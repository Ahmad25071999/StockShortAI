
import argparse, pandas as pd
from dotenv import load_dotenv
from src.utils.logging import get_logger
from src.data.loader import load_ohlcv
from src.signals.rules import short_signal

log = get_logger("main")

def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--mode", choices=["backtest"], default="backtest")
    p.add_argument("--symbol", default="AAPL")
    p.add_argument("--start", default="2024-01-01")
    p.add_argument("--end", default="2024-06-01")
    return p.parse_args()

def main():
    load_dotenv()
    args = parse_args()
    df = load_ohlcv(args.symbol, args.start, args.end)
    sig = short_signal(df)
    log.info(f"Generated {sig.sum()} short signals")
    print(sig.tail())

if __name__ == "__main__":
    main()
