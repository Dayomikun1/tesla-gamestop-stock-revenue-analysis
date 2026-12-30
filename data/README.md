# Chart data

Each CSV has one observation per row. Dates use YYYY-MM-DD and increase from oldest to newest. The files contain only observations included in the historical dashboard.

| File | Observation | First date | Last date | Rows |
| --- | --- | --- | --- | ---: |
| [TSLA_price.csv](TSLA_price.csv) | Tesla trading day | 2010-06-29 | 2021-06-14 | 2,759 |
| [TSLA_rev.csv](TSLA_rev.csv) | Tesla quarter | 2009-06-30 | 2021-03-31 | 47 |
| [GME_price.csv](GME_price.csv) | GameStop trading day | 2002-02-13 | 2021-06-14 | 4,867 |
| [GME_rev.csv](GME_rev.csv) | GameStop quarter | 2005-01-31 | 2020-04-30 | 62 |

- **Date** is the local trading date for prices and the period end for revenue. The period end may precede the earnings announcement.
- **Close** is the adjusted closing price in USD per share from Yahoo Finance via yfinance. Historical adjustments can change between downloads.
- **Revenue** is quarterly sales in millions of USD, scraped from the IBM Skills Network copies of the Macrotrends tables for [Tesla](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/revenue.htm) and [GameStop](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/stock.html).

The revenue tables have different reporting calendars. A blank amount is omitted. For example, Tesla has no reported value for December 2009 in this source. Tesla revenue starts before its first trading day. GameStop revenue stops over a year before the last trading day displayed. No missing quarter is imputed.
