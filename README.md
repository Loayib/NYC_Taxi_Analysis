# NYC Yellow Taxi Analysis: 2023 H1

A hypothesis driven analysis of approximately 19 million NYC yellow taxi trips from January until June 2023, built to answer one question: When and where is a yellow taxi most profitable per minute of driver time?

The project moves from raw data to operator recommendations across eight notebooks: cleaning, exploration, demand, revenue, airport economics, machine learning, and synthesis.

## Key Findings

1. **The busiest hour is not the most profitable hour**: Demand peaks at 6pm, but revenue per minute of driver time peaks at 5am, with roughly a 62% premium over the evening rush.
2. **Volume and revenue efficiency are separate axes**: The busiest pickup zones are not the highest earning ones, busy zones that were low value were exposed by a rank gap analysis, and vice versa.
3. **Airport drop offs are the most profitable trip type per minute**: While having $1.81/min for airport drop offs versus the $1.34/min for city trips, they are almost 3.8x rarer than airport pickups, which indicates a frequency versus ticket size tradeoff.
4. **NYC pickup zones cluster into three operator relevant types**: Dense Urban Core, Airport Long Haul, and Outer Borough Residential, each calling for a different driver strategy.
5. **Revenue per minute is around 70% predictable**: From structural features such as zone, hour, trip distance, zone busyness, a Random Forest Regression reached an R2 of 0.70. It was also displayed that average trip distance was by far the strongest predictor.

## Dataset

NYC TLC Yellow Taxi trip records, January–June 2023.

* **Raw:** 19.4M rows
* **Cleaned:** 18,118,246 rows × 26 columns
* Cleaning removed invalid dates, non positive fares, impossible trip distances/durations, invalid rate codes, and null/zero passenger counts.

Data files are not included in the repository (see `.gitignore`). The raw parquet files are available from the [NYC TLC Trip Record Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page) page.

## Notebooks

| # | **Notebook** | **Summary** |
|---|----------|---------|
| 01 | **First Look** | Initial inspection of the raw data identifies the data quality issues that need fixing. |
| 02 | **Cleaning** | Applies the cleaning rules, 19.4M to 18.1M rows, documented step by step. |
| 03 | **EDA** | Distributions of trip distance, borough volume, fares, passenger count, hourly volume, and payment types. |
| 04 | **Demand Analysis** | Hourly demand, a day by hour demand heatmap, and the busiest pickup zones. |
| 05 | **Revenue Analysis** | Demand vs revenue divergence, revenue per minute peaks at 5am, not at the demand peak. |
| 06 | **Airport vs City Trips** | Whether airport trips are a different business and which airport trips pay best per minute. |
| 07 | **Clustering and Predictions** | Two models: KMeans clusters zones into three operator types, regression models predict revenue per minute. |
| 08 | **Business Recommendations** | Operator strategies and the tradeoff each one accepts. |

## Project Structure

```
nyc-taxi/
├── notebooks/        01–08, the analysis narrative
├── queries/          SQL files, one per analysis question (run via utils.run_query)
├── visualizations/   viz.py: TaxiViz, an OOP charting class used across notebooks 03–07
├── tests/            test.py: unittest suite validating the cleaning invariants
├── utils.py          shared helpers: data loading, zone-lookup merge, query runner, model evaluation
├── data/             raw and cleaned data (not tracked)
└── README.md
```

## Tech Stack

Python, pandas, NumPy, SQLite, scikit-learn, matplotlib, seaborn

## How to Reproduce

1. Clone the repository.
2. Install dependencies: `pandas`, `numpy`, `scikit-learn`, `matplotlib`, `seaborn`, `fastparquet`.
3. Download the NYC TLC yellow taxi parquet files for 2023-01 through 2023-06 into `data/raw/`.
4. Run the notebooks in order, from 01 to 08. Notebook 02 produces the cleaned parquet that the rest depend on.
5. Run the test suite: `python tests/test.py`.
