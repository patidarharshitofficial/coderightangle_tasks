# Bookstore sales forecast

**Can an annual sales plan improve on repeating the previous year?**

A seasonal baseline repeats last year. A damped Holt–Winters model estimates trend and seasonal effects. The ten annual rolling tests use only earlier observations. The final comparison reserves all of 2025.

- Rolling MAE favored Holt–Winters at USD 71.6 million versus 82.0 million for the baseline.
- The baseline won the separate 2025 holdout. The earlier selection stays fixed to avoid choosing a model on the final test.
- The simulated December 2026 peak is USD 997.5 million. The empirical 90% range spans roughly USD 782–1,213 million. All twelve holdout months fell within the historical error band.

| 2025 holdout | MAE, USD m | RMSE, USD m | MAPE |
|---|---:|---:|---:|
| Repeat last year | 36.67 | 47.14 | 5.36% |
| Holt–Winters | 48.10 | 58.66 | 7.68% |

![Historical forecast with empirical range](reports/forecast.png)

[Rolling scores](reports/rolling_scores.csv) · [Unseen-year predictions](reports/holdout.csv) · [Simulated monthly plan](reports/plan_2026.csv)

## Source and reuse

US Census Bureau, [Retail Sales, Book Stores, MRTSSM451211USN](https://fred.stlouisfed.org/series/MRTSSM451211USN), via FRED, Federal Reserve Bank of St. Louis. US government data, public domain with citation requested. The included table contains 312 complete monthly observations from January 2000 through December 2025 in millions of current US dollars, without seasonal adjustment. Later months are excluded to simulate the December 2025 decision.

## Reproduce

Use Python 3.12 and the [shared requirements](../requirements.txt). Install with `python -m pip install -r requirements.txt` from the repository root. Follow the [input setup](../README.md) for the retail tasks. Open the [executed notebook](notebooks/bookstore_forecast.ipynb) in JupyterLab and choose Restart Kernel and Run All Cells. All relative paths are resolved from this task folder or its notebooks directory.

The work uses pandas, NumPy and Matplotlib and statsmodels. [Watch the captioned explanation](reports/Task_4_walkthrough.mp4).

## What the analysis teaches

One test year and a long series of historical tests can favor different models. A simple benchmark keeps that difference visible.

AI disclosure — ChatGPT generated the code, analysis and presentation materials with user direction.
