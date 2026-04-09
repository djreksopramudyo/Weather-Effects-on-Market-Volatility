"""
Daniswara Jati Reksopramudyo
CSE 163
Tests the data processing logic to ensure the mathematical
calculations and feature engineering are correct.
"""

import data_processing
import math

WEATHER_FILE = "weather.csv"


def test_features() -> None:
    """
    Tests if the engineering functions create the correct columns
    and calculate accurate mathematical values.
    """
    data = data_processing.load_clean_merge(WEATHER_FILE)

    assert 'volatility' in data.columns
    assert 'extreme_weather' in data.columns
    assert 'previous_volume' in data.columns

    first_row = data.iloc[0]
    expected_vol = (first_row['High'] - first_row['Low']) / first_row['Open']
    assert math.isclose(first_row['volatility'], expected_vol)

    assert data['previous_volume'].isnull().sum() == 0


def main() -> None:
    test_features()
    print("All project tests passed!")


if __name__ == '__main__':
    main()
