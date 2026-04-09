"""
Daniswara Jati Reksopramudyo
CSE 163
This module runs the statistical tests, trains the machine
learning model, and generates visualizations for the report.
"""

import pandas as pd
import matplotlib.pyplot as plt
import scipy.stats as stats
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
import data_processing

WEATHER_FILE = "weather.csv"


def analyze_rq1(data: pd.DataFrame) -> None:
    """
    Analyzes trading volume differences based on rain and saves a histogram.
    """
    rainy = data[data['is_rainy']]['Volume']
    dry = data[~data['is_rainy']]['Volume']
    t_stat, p_val = stats.ttest_ind(rainy, dry)

    print("RQ1 - T-Test P-value:", p_val)

    plt.hist(dry, bins=30, alpha=0.5, label='Dry Days', color='blue')
    plt.hist(rainy, bins=30, alpha=0.5, label='Rainy Days', color='orange')
    plt.title("RQ1: Distribution of Trading Volume (Dry vs Rainy)")
    plt.xlabel("Trading Volume")
    plt.ylabel("Frequency (Number of Days)")
    plt.legend()

    plt.savefig("rq1_volume.png")
    plt.clf()


def analyze_rq2(data: pd.DataFrame) -> None:
    """
    Analyze market volatility based on extreme weather & saves a scatter plot.
    """
    extreme = data[data['extreme_weather']]['volatility']
    normal = data[~data['extreme_weather']]['volatility']

    print("RQ2 - Extreme Volatility Mean:", extreme.mean())
    print("RQ2 - Normal Volatility Mean:", normal.mean())

    plt.scatter(data['PRCP'], data['volatility'], alpha=0.5, color='teal')

    threshold = data['PRCP'].quantile(0.9)
    plt.axvline(x=threshold, color='red', linestyle='--',
                label='Extreme Weather Threshold (90th %)')

    plt.title("RQ2: Precipitation vs Market Volatility")
    plt.xlabel("Precipitation (inches)")
    plt.ylabel("Volatility ((High - Low) / Open)")
    plt.legend()

    plt.savefig("rq2_volatility.png")
    plt.clf()


def analyze_rq3(data: pd.DataFrame) -> None:
    """
    Trains a Linear Regression model to predict volume and saves a plot.
    """
    features = data[['PRCP', 'TMAX', 'previous_volume']]
    target = data['Volume']

    x_train, x_test, y_train, y_test = train_test_split(
        features, target, test_size=0.2, random_state=42
    )

    model = LinearRegression()
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)

    r2 = r2_score(y_test, predictions)
    print("RQ3 - Linear Regression R2 Score:", r2)

    plt.scatter(y_test, predictions, alpha=0.5)
    plt.xlabel("Actual Volume")
    plt.ylabel("Predicted Volume")
    plt.title("RQ3: Actual vs Predicted Trading Volume")
    plt.savefig("rq3_regression.png")
    plt.clf()


def main() -> None:
    data = data_processing.load_clean_merge(WEATHER_FILE)
    analyze_rq1(data)
    analyze_rq2(data)
    analyze_rq3(data)


if __name__ == '__main__':
    main()
