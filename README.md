# RetailLens | Retail sales and returns

Which product should a retailer investigate first? This Streamlit dashboard compares sales, refunds and return rates for 1,000 simulated orders from January to June 2026. Filter by product or month and download the results as CSV.

![Sales, returns and monthly net sales](dashboard.png)

## Findings

Speakers and headphones each had 204 orders. Customers returned 34 headphone orders (16.7%) and 21 speaker orders (10.3%). Headphones accounted for INR 64,500 of the INR 147,600 refunded, about 44%. A useful next step would be to collect return reasons before deciding on a fix.

Across all products, 8.3% of orders were returned, representing 9.3% of gross sales. The two percentages differ because order values vary.

## Run locally

Use Python 3.12 in a virtual environment.

    python -m pip install -r requirements.txt
    python -m streamlit run app.py

Run `python analyze.py` to rebuild the static Matplotlib dashboard and CSV summaries.

## Method and limitations

- pandas trims product names and removes six duplicate records from 1,006 rows. Each order contains one product and may include multiple units.
- SQLite groups orders by product in `products.sql`. Return rate is the number of returned orders divided by all orders in each group.
- Net sales equal gross sales minus full refunds, attributed to the original order month. Costs are unavailable, so profit cannot be calculated.
- `generate.py` recreates the sample CSV using fixed prices and simulated return probabilities. The results illustrate the method and do not represent a real retailer.
