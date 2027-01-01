# Code Right Angle · Data Science

Five reproducible analyses of public data. Each project includes an executed notebook, charts, numerical results, its source attribution and a captioned walkthrough.

**AI disclosure** — ChatGPT generated the code, analysis, interpretations and presentation materials with user direction. The notebooks were run on the cited datasets. These are AI-assisted case studies.

| Task | Study | Main finding |
|---|---|---|
| 1 | [Bike-share exploration](01_bike_exploration/) | The peak shifts by four hours. |
| 2 | [Cleaning a retail import](02_retail_cleaning/) | Flagged lines account for 37.9% of gross value. |
| 3 | [Customer segmentation](03_customer_segments/) | 911 buyers account for 63.9% of gross purchases. |
| 4 | [Bookstore sales forecast](04_bookstore_forecast/) | The winner changes in the final forecast year. |
| 5 | [Bike-share operations](05_bike_operations/) | The calendar rule limits large errors. |

## How to run

Use Python 3.12 and run the following commands from the repository root in a fresh environment.

```bash
python -m pip install -r requirements.txt
python -m jupyter lab
```

Open each notebook from the corresponding notebooks directory and choose Restart Kernel and Run All Cells. For local HTML reports, download or extract the files before opening. The charts work without internet access.

## Retail inputs

The private ZIP includes the working files with remapped customer keys. The public version contains summaries and omits individual transaction and customer records. If the inputs are absent, run this command from the root before opening tasks 2 and 3.

```bash
python 03_customer_segments/src/prepare.py
```

This downloads the [UCI workbook archive](https://archive.ics.uci.edu/static/public/352/online+retail.zip) and writes both inputs locally. You can also provide its downloaded ZIP path as the first argument. Keep the local retail data folders out of public commits.

## Reading guide

Start with the [operations report](05_bike_operations/reports/Operations_Report.pdf) and [offline dashboard](05_bike_operations/reports/dashboard.html). The dashboard and all reports use historical data. Each task folder documents its inputs and licenses. The walkthroughs have on-screen captions and no audio.

[Data sources](https://archive.ics.uci.edu/) include UCI Bike Sharing and Online Retail under CC BY 4.0, US Census Bureau bookstore sales via FRED and federal holiday dates from US OPM. Full credits, modifications and source links appear in the project notes.
