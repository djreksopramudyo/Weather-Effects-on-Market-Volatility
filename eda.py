"""
Daniswara Jati Reksopramudyo
CSE 163
Performs exploratory data analysis on NOAA weather
data and SPY stock data to examine relationships between rain
and trading volume.
"""

import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt
import scipy.stats as stats

WEATHER_FILE = "weather.csv"


def load_and_merge_data(weather_path: str) -> pd.DataFrame:
    """
    Takes in a file path for weather data and returns a merged
    DataFrame containing weather and SPY stock data from 2018 to 2025.
    """
    weather = pd.read_csv(weather_path)
    weather['DATE'] = pd.to_datetime(weather['DATE'])

    spy = yf.download("SPY", start="2018-01-01", end="2025-01-01")
    spy.columns = [col[0] for col in spy.columns]
    spy = spy.reset_index()
    spy['Date'] = pd.to_datetime(spy['Date'])

    merged = weather.merge(spy, left_on='DATE', right_on='Date', how='inner')
    merged['is_rainy'] = merged['PRCP'] > 0

    return merged


def plot_precipitation_vs_volume(data: pd.DataFrame) -> None:
    """
    Saves a scatter plot of daily precipitation against SPY trading volume
    from the given data.
    """
    plt.scatter(data['PRCP'], data['Volume'])
    plt.title("Daily Precipitation vs SPY Trading Volume")
    plt.xlabel("Precipitation (inches)")
    plt.ylabel("Trading Volume")

    plt.savefig("prcp_vs_volume.png")
    plt.clf()


def plot_volume_by_weather(data: pd.DataFrame) -> None:
    """
    Calculates average trading volume for dry and rainy days from the
    given data and saves a bar chart.
    """
    avg_volume = data.groupby('is_rainy')['Volume'].mean()

    plt.bar(["Dry Days", "Rainy Days"], avg_volume.values)
    plt.title("Average SPY Trading Volume: Dry vs Rainy Days")
    plt.xlabel("Weather Condition")
    plt.ylabel("Average Trading Volume")

    plt.savefig("volume_by_weather.png")
    plt.clf()


def run_t_test(data: pd.DataFrame) -> None:
    """
    Performs a T-test to compare trading volume on rainy vs dry days
    and prints the result.
    """
    rainy_volume = data[data['is_rainy']]['Volume']
    dry_volume = data[~data['is_rainy']]['Volume']

    t_stat, p_value = stats.ttest_ind(rainy_volume, dry_volume)

    print("T-Test Results")
    print("T-statistic:", t_stat)
    print("P-value:", p_value)


def main() -> None:
    data = load_and_merge_data(WEATHER_FILE)
    plot_precipitation_vs_volume(data)
    plot_volume_by_weather(data)
    run_t_test(data)


if __name__ == '__main__':
    main()
