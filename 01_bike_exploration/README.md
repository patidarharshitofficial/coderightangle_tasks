# Bike-share exploration

**When does Washington, DC need the most bikes?**

The file covers 17,379 observed hours. Of 17,544 possible timestamps, 165 are absent. All recorded counts reconcile to registered plus casual rentals. The six questions cover distribution, timing, rider mix, seasonality, weather and growth.

- The typical hour had 142 rentals by the median. The mean was 189 and the maximum was 977.
- Workdays peaked at 17:00 with 525 rentals per hour. On days off the peak moved to 13:00 with 373.
- Casual users accounted for 31.7% of trips on days off and 13.2% on workdays.

![Mean hourly demand by schedule](reports/02_hours.png)

![Trip shares by day type](reports/03_mix.png)

The remaining charts and [interactive view](reports/interactive.html) cover temperature, weather, monthly seasonality and growth. The interactive HTML opens locally after download.

## Source and reuse

Hadi Fanaee-T, [Bike Sharing](https://doi.org/10.24432/C5W894), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Hourly data for 2011–2012 are included unchanged. Charts and summaries are derived.

## Reproduce

Use Python 3.12 and the [shared requirements](../requirements.txt). Install with `python -m pip install -r requirements.txt` from the repository root. Follow the [input setup](../README.md) for the retail tasks. Open the [executed notebook](notebooks/bike_exploration.ipynb) in JupyterLab and choose Restart Kernel and Run All Cells. All relative paths are resolved from this task folder or its notebooks directory.

The work uses pandas, NumPy and Matplotlib plus Plotly. [Watch the captioned explanation](reports/Task_1_walkthrough.mp4).

## What the analysis teaches

The missing timestamps matter when comparing averages. A systemwide demand peak does not reveal which station is empty.

AI disclosure — ChatGPT generated the code, analysis and presentation materials with user direction.
