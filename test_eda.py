"""
Daniswara Jati Reksopramudyo
CSE 163
Tests the functions in eda.py to ensure data processing and
merging are correct.
"""

from eda import load_and_merge_data

WEATHER_FILE = "weather.csv"


def test_merge_columns() -> None:
    """
    Tests if load_and_merge_data correctly creates the is_rainy
    column and maintains the required financial data columns.
    """
    data = load_and_merge_data(WEATHER_FILE)

    assert 'is_rainy' in data.columns
    assert 'Volume' in data.columns
    assert 'High' in data.columns
    assert data['SNWD'].isna().sum() == 0


def main() -> None:
    test_merge_columns()
    print("All EDA tests passed!")


if __name__ == '__main__':
    main()
