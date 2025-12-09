#Helper Functions

import matplotlib.pyplot as plt

from os import system, name

# Function to Clear the Screen
def clear_screen():
    if name == "nt": # User is running Windows
        _ = system('cls')
    else: # User is running Linux or Mac
        _ = system('clear')

# Function to sort the stock list (alphabetical)
def sortStocks(stock_list):
    ## Sort the stock list
    try:
        stock_list.sort(key=lambda s: s.symbol)
    except Exception:
        pass


# Function to sort the daily stock data (oldest to newest) for all stocks
def sortDailyData(stock_list):
    for stock in stock_list:
        try:
            stock.DataList.sort(key=lambda d: d.date)
        except Exception:
            pass

# Function to create stock chart
def display_stock_chart(stock_list,symbol):
    # locate stock
    target = None
    for stock in stock_list:
        if stock.symbol == symbol:
            target = stock
            break
    if target is None or len(target.DataList) == 0:
        return

    dates = [d.date for d in target.DataList]
    prices = [d.close for d in target.DataList]

    plt.figure()
    plt.plot(dates, prices, marker=None, linewidth=2)
    plt.title(f"{symbol} Price History")
    plt.xlabel("Date")
    plt.ylabel("Close Price")
    plt.grid(True)
    plt.gcf().autofmt_xdate()
    plt.show()