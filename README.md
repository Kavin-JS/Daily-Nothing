# Daily Nothing

This repo used to make random empty commits. Now it does one small useful thing: every morning it logs the previous day's average air quality in Chennai.

<!-- latest -->**31 December 2026:** PM2.5 19.2 µg/m³, PM10 24.9 µg/m³<!-- /latest -->

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="data/dark.svg">
    <img src="data/light.svg" alt="Bar chart of daily average PM2.5 in Chennai over the last 90 days, with India's 24-hour limit of 60 marked" width="100%">
  </picture>
</p>

GitHub Actions runs the script once a day and commits only when there is a new reading. If a run is missed, the next one fills the gap. These daily commits are automated, even though they carry my name.

The numbers are model estimates for the area around central Chennai, not readings from a monitoring station.

<a id="files"></a>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/readme/dark/h-01.svg">
    <img src=".github/readme/light/h-01.svg" alt="Files" width="100%">
  </picture>
</p>

| File | Job |
|---|---|
| [`data/chennai.csv`](data/chennai.csv) | One row per day: date, PM2.5 and PM10 in µg/m³ |
| [`scripts/update.py`](scripts/update.py) | Gets the readings, updates the CSV, the chart and this page |
| [`.github/workflows/air-quality.yml`](.github/workflows/air-quality.yml) | Runs the script every day |

To run it yourself, use `python3 scripts/update.py` (Python 3.10 or newer, nothing to install).

Air quality data by [Open-Meteo](https://open-meteo.com/en/docs/air-quality-api), based on CAMS forecasts from the Copernicus Atmosphere Monitoring Service, under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). I average the hourly values by day.

---

<p align="center">
  <a href="https://github.com/Kavin-JS">Kavin J S</a> still does nothing here. The robot does the work.<br>
  <a href="https://kavinjs.me">Portfolio</a> · <a href="https://www.linkedin.com/in/kavinjs/">LinkedIn</a> · <a href="https://leetcode.com/u/kavinjs/">LeetCode</a> · <a href="mailto:kavinjs.dev@gmail.com">Email</a>
</p>
