"""
Daniswara Jati Reksopramudyo
CSE 163
This module loads, cleans, and merges the NOAA weather data
with the SPY stock data to prepare it for analysis.
"""

import pandas as pd
import yfinance as yf


def load_clean_merge(weather_path: str) -> pd.DataFrame:
    """
    Takes in a file path for weather data. Returns a cleaned,
    merged DataFrame with new features for analysis.
    """
    # Load weather data
    weather = pd.read_csv(weather_path)
    weather['DATE'] = pd.to_datetime(weather['DATE'])

    # Download SPY data
    spy = yf.download("SPY", start="2018-01-01", end="2025-01-01")
    spy.columns = [col[0] for col in spy.columns]
    spy = spy.reset_index()
    spy['Date'] = pd.to_datetime(spy['Date'])

    # Merge datasets
    merged = weather.merge(spy, left_on='DATE', right_on='Date', how='inner')

    # RQ1 Feature: Rainy vs Dry
    merged['is_rainy'] = merged['PRCP'] > 0

    # RQ2 Features: Volatility and Extreme Weather
    merged['volatility'] = (merged['High'] - merged['Low']) / merged['Open']
    threshold = merged['PRCP'].quantile(0.9)
    merged['extreme_weather'] = merged['PRCP'] >= threshold

    # RQ3 Feature: Previous day volume
    merged['previous_volume'] = merged['Volume'].shift(1)

    merged = merged.dropna(subset=['previous_volume'])

    return merged
