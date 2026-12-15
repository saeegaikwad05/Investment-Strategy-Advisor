from flask import Flask, render_template, request
import pandas as pd
from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
import plotly.graph_objects as go
import plotly.io as pio
app=Flask(__name__); DATA=Path(__file__).parent/"data"/"market_history.csv"
def forecast(df):
    x=df.sort_values("date").copy()
    for lag in [1,2,3,5,10]: x[f"lag_{lag}"]=x.close.shift(lag)
    x["ma_5"]=x.close.shift(1).rolling(5).mean(); x["ma_20"]=x.close.shift(1).rolling(20).mean()
    x=x.dropna(); features=[c for c in x if c.startswith("lag_") or c.startswith("ma_")]
    split=int(len(x)*.8); train,test=x.iloc[:split],x.iloc[split:]
    model=RandomForestRegressor(n_estimators=100,max_depth=6,random_state=42,n_jobs=-1)
    model.fit(train[features],train.close); mae=mean_absolute_error(test.close,model.predict(test[features]))
    model.fit(x[features],x.close); estimate=float(model.predict(x[features].tail(1))[0])
    return estimate,mae
@app.route("/",methods=["GET","POST"])
def index():
    data=pd.read_csv(DATA,parse_dates=["date"]); ticker=request.form.get("ticker","ALPH")
    chosen=data[data.ticker==ticker].sort_values("date"); estimate,mae=forecast(chosen)
    fig=go.Figure(go.Scatter(x=chosen.date,y=chosen.close,name="Historical close"))
    fig.update_layout(title=f"{ticker} — historical closing price",template="plotly_white",xaxis_title="Date",yaxis_title="Synthetic price units")
    chart=pio.to_html(fig,full_html=False,include_plotlyjs="cdn")
    return render_template("index.html",ticker=ticker,tickers=sorted(data.ticker.unique()),latest=chosen.close.iloc[-1],estimate=estimate,mae=mae,chart=chart)
if __name__=="__main__": app.run(debug=True)
