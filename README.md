# Investment Strategy Advisor
Flask-based educational price-analysis demo with a Random Forest regression baseline, historical price chart, one-step estimate and chronological holdout MAE.

## Dataset
`data/market_history.csv` contains generated business-day prices for fictional tickers ALPH, BETA and GAMM. These are synthetic, not exchange prices.

## Run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000.

## Method
Lagged closing prices and rolling averages are model features. The earliest 80% of prepared rows train the model and the final 20% provide a basic holdout metric.

## Disclaimer
Educational project only, not financial advice. Synthetic data and this simple model cannot establish real-world predictive performance. Do not use outputs to trade or allocate money.
