
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

def ema(series, n): return series.ewm(span=n, adjust=False).mean()
def rsi(series, n=14):
    delta = series.diff()
    up = delta.clip(lower=0).rolling(n).mean()
    down = (-delta.clip(upper=0)).rolling(n).mean()
    rs = up / (down + 1e-9)
    return 100 - (100 / (1 + rs))

def get_sentiment_score(news: list[str]) -> float:
    if not news: return 0
    analyzer = SentimentIntensityAnalyzer()
    scores = [analyzer.polarity_scores(n)["compound"] for n in news]
    return sum(scores) / len(scores)

def short_signal(df: pd.DataFrame, ema_fast=10, ema_slow=30, rsi_period=14, sentiment_threshold=-0.2) -> pd.Series:
    f = ema(df["close"], ema_fast)
    s = ema(df["close"], ema_slow)
    r = rsi(df["close"], rsi_period)
    sig = pd.Series(0, index=df.index)
    sig[(f < s) & (r > 70)] = -1  # overbought + crossdown
    return sig
