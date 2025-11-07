# Sea Level Predictor

This project analyzes and predicts sea level rise using historical data from the EPA. It generates a scatter plot of sea level measurements over time and fits two linear regression lines: one for the entire dataset (1880-2050) and another for data from 2000 onwards (2000-2050).

## Files

- `main.py`: Entry point to run the sea level predictor and generate the plot.
- `sea_level_predictor.py`: Contains the `draw_plot()` function that reads data, performs analysis, and creates the plot.
- `epa_sea_level.csv`: CSV file with historical sea level data (Year, CSIRO Adjusted Sea Level, etc.).
- `test_module.py`: Unit tests for verifying plot labels and title.
- `README.md`: This file.

## Requirements

- Python 3.x
- pandas
- matplotlib
- scipy

Install dependencies using pip:

```
pip install pandas matplotlib scipy
```

## Usage

1. Ensure `epa_sea_level.csv` is in the same directory as the scripts.
2. Run the main script:

```
python main.py
```

This will generate `sea_level_plot.png` with the scatter plot and regression lines.

## Testing

Run the unit tests to verify the plot's title and axis labels:

```
python test_module.py
```

## Output

The script saves a plot image `sea_level_plot.png` showing:
- Scatter points of sea level vs. year.
- Red line: Best fit from 1880 to 2050.
- Green line: Best fit from 2000 to 2050.
- Labels: Year on x-axis, Sea Level (inches) on y-axis.
- Title: "Rise in Sea Level".
