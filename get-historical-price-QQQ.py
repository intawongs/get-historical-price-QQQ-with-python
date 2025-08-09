import yfinance as yf

qqq = yf.Ticker("QQQ")
data = qqq.history(period="1y") 
print(data)
#
data_custom = qqq.history(start="2024-01-01", end="2024-12-31")
print(data_custom)
