
import pandas as pd, numpy as np

def load_ohlcv(symbol: str, start: str, end: str) -> pd.DataFrame:
    idx = pd.date_range(start, end, freq="B")
    rng = np.random.default_rng(42)
    price = np.cumsum(rng.normal(0, 2, len(idx))) + 150
    df = pd.DataFrame(index=idx)
    df["open"] = price + rng.normal(0, 1, len(idx))
    df["high"] = df["open"] + np.abs(rng.normal(1, 0.5, len(idx)))
    df["low"] = df["open"] - np.abs(rng.normal(1, 0.5, len(idx)))
    df["close"] = df["open"] + rng.normal(0, 1.5, len(idx))
    df["volume"] = rng.integers(100_000, 500_000, len(idx))
    return df
