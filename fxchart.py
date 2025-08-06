

import yfinance as yf
import pandas,datetime
from bokeh.plotting import figure, show, output_file

start = datetime.datetime(2025,5,1)
end = datetime.datetime.now()

df = yf.download("GOOG", start=start,end=end)

def inc_dec(row):
    close_val = row["Close"].item()  # Extract scalar value
    open_val = row["Open"].item()    # Extract scalar value

    if close_val > open_val:
        return "Increase"
    elif close_val < open_val:
        return "Decrease"
    else:
        return "Equal"




df["Status"] = df.apply(inc_dec, axis=1)
df["Middle"] = (df.Open + df.Close)/2
df["Height"] = abs(df.Close - df.Open)
df["Color"] = df["Status"].map({"Increase": "green", "Decrease": "red", "Equal": "gray"})


p = figure(x_axis_type='datetime',width=1000, height=300, sizing_mode='scale_width')
p.title = 'Candlestick Chart'
p.grid.grid_line_alpha = 0.1
p.add_tools("pan", "wheel_zoom", "box_zoom", "reset")  # Adds zoom & reset tools



hours_12 = 12*60*60*1000

p.segment(df.index,df.High,df.index,df.Low,color='Black')

p.rect(df.index[df.Status=="Increase"],df.Middle[df.Status=="Increase"],hours_12, df.Height[df.Status=="Increase"],fill_color='green',line_color='green')

p.rect(df.index[df.Status=="Decrease"],df.Middle[df.Status=="Decrease"],hours_12, df.Height[df.Status=="Decrease"],fill_color='red',line_color='red')

output_file("CS.html")
show(p)
print(df["Status"].value_counts())







































'''
import yfinance as yf

# Define the ticker symbol
ticker_symbol = "MSFT"

# Create a Ticker object
ticker = yf.Ticker(ticker_symbol)

# Fetch historical market data for the last 30 days
historical_data = ticker.history(period="1mo")  # data for the last month

# Display a summary of the fetched data
print(f"Summary of Historical Data for {ticker_symbol}:")
print(historical_data[['Open', 'High', 'Low', 'Close', 'Volume']])
'''