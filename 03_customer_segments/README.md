# Customer segmentation

**Which buyers warrant different retention offers?**

Positive identified lines become one record per buyer. Frequency counts invoices. Gross spending excludes refunds. December 10, 2011 is the reference day. K-means uses standardized log features.

- 911 Champions generated 63.9% of value among 4,338 buyers.
- The elbow was at four clusters. Two gave the best silhouette, 0.433 versus 0.334 at four. Ward clustering scored 0.411 with two clusters.
- All Champions fall in cluster 1. The 406 At risk buyers split 123 and 283 across the two clusters. Use the specific rule labels for campaigns.

![Customer and value share](reports/segments.png)

| Group | Buyers | Days since order | Orders | Mean GBP | Value share | Suggested test |
|---|---:|---:|---:|---:|---:|---|
| Champions | 911 | 12.8 | 11.50 | 6,230 | 63.87% | Early access |
| At risk | 406 | 144.1 | 3.88 | 2,177 | 9.95% | Reminder with holdout |
| Loyal | 381 | 39.5 | 5.80 | 2,161 | 9.27% | Complementary bundle |
| Recent | 720 | 17.7 | 1.96 | 916 | 7.42% | Second-order guide |
| Dormant | 1,321 | 207.5 | 1.39 | 345 | 5.12% | Verify opt-in |
| Developing | 599 | 52.7 | 1.71 | 650 | 4.38% | Replenishment reminder |

[Full segment results](reports/segments.csv) · [Clustering diagnostics](reports/diagnostics.csv) · [Cross-tabulation](reports/rule_vs_cluster.csv). Recency, frequency and spend are group means. The notebook writes the private RFM table locally.

## Source and reuse

Daqing Chen, [Online Retail](https://doi.org/10.24432/C5BW33), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). All 541,909 source lines are used. The working file omits product descriptions and substitutes sequential buyer keys. Reports aggregate qualifying purchases.

## Reproduce

Use Python 3.12 and the [shared requirements](../requirements.txt). Install with `python -m pip install -r requirements.txt` from the repository root. Follow the [input setup](../README.md) for the retail tasks. Open the [executed notebook](notebooks/customer_segments.ipynb) in JupyterLab and choose Restart Kernel and Run All Cells. All relative paths are resolved from this task folder or its notebooks directory.

The work uses pandas, NumPy and Matplotlib, scikit-learn and SciPy. [Watch the captioned explanation](reports/Task_3_walkthrough.mp4).

## What the analysis teaches

Feature scales determine the distances that drive clustering. Rules can separate buyers who look similar to an unsupervised algorithm.

AI disclosure — ChatGPT generated the code, analysis and presentation materials with user direction.
