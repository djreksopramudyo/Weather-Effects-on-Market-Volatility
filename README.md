# Weather Effects on Market Volatility

## Required Installations
To run this project, you will need to install specific external libraries. Open your terminal and run the following command:
`pip install pandas matplotlib yfinance scipy scikit-learn`

## Provided Files
1. `weather.csv`: The raw dataset from NOAA containing daily weather summaries for Central Park, NY.
2. `data_processing.py`: This module handles downloading the stock data from Yahoo Finance, merging it with the weather data, and engineering the features (like volatility and extreme weather thresholds).
3. `analysis.py`: This is the main executable script. It imports the processed data, runs the T-tests, trains the Linear Regression model, and generates the required visual charts.
4. `test_project.py`: A testing suite that uses `assert` statements to verify that the data merging, row shifting, and volatility math are completely accurate.

## Step-by-Step Instructions
1. Ensure that `weather.csv`, `data_processing.py`, `analysis.py`, and `test_project.py` are all located in the same directory.
2. Open a terminal in that specific directory.
3. First, verify the data logic by running the test file: 
   `python test_project.py`
4. Once the tests pass, run the main analysis program: 
   `python analysis.py`
5. The terminal will print the statistical results (P-values, Means, and R^2 scores). The program will also save three PNG image files in the directory containing the visual charts for the report.