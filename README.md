# Tesla and GameStop | Share prices and quarterly revenue

**How closely did share prices track sales?** Between Q1 2018 and Q1 2021, Tesla’s quarter-end share price rose to 12.55 times its starting value while quarterly revenue rose to 3.05 times its starting value. GameStop’s January 2021 spike occurred after the last available revenue observation, so this dataset cannot tell us whether sales moved with it.

[Read the executed notebook](notebooks/stock_revenue_analysis.ipynb) · [Download the interactive dashboard](https://github.com/Dayomikun1/tesla-gamestop-stock-revenue-analysis/raw/refs/heads/main/docs/index.html) · [Explore the data](data/)

![Tesla and GameStop dashboard showing daily adjusted prices above quarterly revenue, with a shaded gap after GameStop’s final reported quarter.](assets/dashboard.png)

Open the downloaded HTML file in a browser. The dashboard works offline. Switch between full history, 2018–21 and 2020–21, then hover or tap to inspect values. Each panel uses its own vertical scale.

## What the data show

### Tesla

| Measure | Q1 2018 | Q1 2021 | Ending value ÷ starting value |
| --- | ---: | ---: | ---: |
| Quarter-end adjusted close | $17.74 | $222.64 | 12.55× |
| Quarterly revenue | $3.409 billion | $10.389 billion | 3.05× |

The two measures rose together over the three years, but the share price moved much faster. The comparison uses the last trading day of each quarter, 29 March 2018 and 31 March 2021. These are reporting periods. The figures may have been announced later.

### GameStop

The adjusted close rose from **$4.71 on 31 December 2020** to **$86.88 on 27 January 2021**. By 19 February it had fallen to **$10.15**, an 88.3% decline from the January observation.

GameStop’s quarterly sales show seasonal peaks. Comparing the same quarter year over year, sales fell 34.0% from $1.548 billion in April 2019 to $1.021 billion in April 2020. The series ends there. The shaded gap in the dashboard shows where a comparison with the 2021 price surge would require additional financial reports.

## How the analysis works

1. Retrieve daily adjusted prices for TSLA and GME with **yfinance**. Preserve local trading dates when removing time zones.
2. Use **Requests** and **Beautiful Soup** to find the quarterly tables by their headings. Strip currency formatting and omit blank amounts.
3. Validate unique dates and non-negative values in **pandas**. Keep each series at its original frequency. The four [CSV files](data/) contain 7,626 daily price observations and 109 quarterly revenue observations.
4. Plot the series with **Matplotlib** in Jupyter and build the interactive view with **Plotly**. The historical cutoffs are 14 June 2021 for prices and 30 April 2021 for revenue.

## Reproduce the project

The saved notebook and [offline dashboard](docs/index.html) can be viewed without rerunning the analysis. To rebuild the dashboard from the included CSV files, use Python 3.12 in a virtual environment.

```bash
git clone https://github.com/Dayomikun1/tesla-gamestop-stock-revenue-analysis.git
cd tesla-gamestop-stock-revenue-analysis
python -m pip install -r requirements.txt
python src/build_dashboard.py
```

Open `docs/index.html` in a browser. The [builder](src/build_dashboard.py) combines the chart data, the [HTML template](src/dashboard.html) and the Plotly library into one file.

To refresh the source data, run `python -m jupyterlab`, open [the notebook](notebooks/stock_revenue_analysis.ipynb) and run all cells in order. This requires internet access and replaces the four CSV files. Rerun the builder after the export. Historical adjusted prices can vary slightly across downloads. The written findings refer to the saved historical period.

## Sources and credits

- Daily prices from Yahoo Finance via [yfinance](https://github.com/ranaroussi/yfinance).
- Macrotrends quarterly revenue tables archived by IBM Skills Network for [Tesla](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/revenue.htm) and [GameStop](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/stock.html).
- Adapted from the IBM *Python Project for Data Science* lab by Joseph Santarcangelo and Azim Hirjani. The portfolio analysis adds matched quarter-end comparisons, a data coverage check and an offline interactive dashboard.
