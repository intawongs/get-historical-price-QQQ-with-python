import yfinance as yf

qqq = yf.Ticker("QQQ")
data = qqq.history(period="1y") 
print(data)
#get data from 2024-01-01 to 2024-12-31
data_custom = qqq.history(start="2024-01-01", end="2024-12-31")
print(data_custom)
