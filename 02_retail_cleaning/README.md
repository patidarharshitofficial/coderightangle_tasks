# Cleaning a retail import

**Which invoice lines belong in a customer purchase report?**

The cleaning function parses two date layouts, normalizes aliases and prices, removes normalized repeats and keeps positive identified purchases. The output describes gross purchases. It cannot be reconciled to net receipts without incorporating credits.

- The 42,481 input lines yielded 25,670 usable lines. The six-check quality score rose from 87.04% to 100% for that narrower population.
- Normalizing before deduplication identified 500 repeats, compared with 230 exact repeats in the messy copy.
- The 1,699 lines with more than 27 units represented 37.9% of retained value. They remain flagged because buyers may order in bulk.

![Before and after quality checks](reports/quality.png)

[Cleaning log](reports/cleaning_log.csv) · [Order size comparison](reports/quantity.png) · The local cleaning script writes the cleaned CSV to `data/clean_data.csv`.

## Source and reuse

Daqing Chen, [Online Retail](https://doi.org/10.24432/C5BW33), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The December 2010 extract uses reassigned buyer keys. The local script deliberately adds three formatting faults to a copy. Missing buyers, reversals and duplicate records occur in the source.

## Reproduce

Use Python 3.12 and the [shared requirements](../requirements.txt). Install with `python -m pip install -r requirements.txt` from the repository root. Follow the [input setup](../README.md) for the retail tasks. Run `python 02_retail_cleaning/src/clean.py` from the repository root to generate the private cleaned CSV and summaries. The [daily summary](reports/daily_summary.csv) is available for the public audit. Open the [aggregate audit notebook](notebooks/aggregate_audit.ipynb) in JupyterLab and choose Restart Kernel and Run All Cells. All relative paths are resolved from this task folder or its notebooks directory.

The work uses pandas, NumPy and Matplotlib. [Watch the captioned explanation](reports/Task_2_walkthrough.mp4).

## What the analysis teaches

Formatting affects duplicate detection. Removing every unusual order can erase a large part of the business.

AI disclosure — ChatGPT generated the code, analysis and presentation materials with user direction.
