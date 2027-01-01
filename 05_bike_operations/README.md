# Bike-share operations

**Should availability checks move closer to lunch on days off?**

A date-level join brings together hourly rides, daily counts and observed holidays. Within-day differences are averaged by week. Two paired tests, robust uncertainty estimates and a held-out decision tree inform a pilot.

- In 104 matched weeks, the morning led by 277 rentals on workdays. Midday led by 274 on days off. Both robust Holm-adjusted p-values were below 0.001.
- On 90 eligible holdout days, the tree cut mean absolute error by 3.5% but raised RMSE from 143.1 to 171.4 rides.
- Retain the simple planning rule for now. Pilot pre-lunch checks at matched stations and track empty minutes and relocation costs before expanding.

![Availability by hour and day type](reports/windows.png)

[Four-page business report](reports/Operations_Report.pdf) · [Interactive dashboard](reports/dashboard.html) · [Tests](reports/tests.csv) · [Model comparison](reports/performance.csv)

Download the dashboard and open it in a browser. Year and schedule filters update the totals and four plots. To rebuild the tabular outputs separately, run `python src/pipeline.py` and then `python src/dashboard.py` inside this project. Restarting the notebook also rebuilds the charts and dashboard.

## Source and reuse

Hadi Fanaee-T, [Bike Sharing](https://doi.org/10.24432/C5W894), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Hourly and daily files are joined to observed holiday dates transcribed from the [US Office of Personnel Management](https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/) (US government calendar facts, public domain). The joined panel, chart series and test results are derived.

## Reproduce

Use Python 3.12 and the [shared requirements](../requirements.txt). Install with `python -m pip install -r requirements.txt` from the repository root. Follow the [input setup](../README.md) for the retail tasks. Open the [executed notebook](notebooks/bike_operations.ipynb) in JupyterLab and choose Restart Kernel and Run All Cells. All relative paths are resolved from this task folder or its notebooks directory.

The work uses pandas, NumPy and Matplotlib, SciPy, statsmodels, scikit-learn and Plotly. [Watch the captioned explanation](reports/Task_5_walkthrough.mp4).

## What the analysis teaches

A slightly better typical prediction can still produce worse operational surprises. Testing the schedule requires observations of shortages as well as rentals.

AI disclosure — ChatGPT generated the code, analysis and presentation materials with user direction.
