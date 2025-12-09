# Summary: This module contains the user interface and logic for a console-based version of the stock manager program.

from datetime import datetime
from stock_class import Stock, DailyData
from utilities import clear_screen, display_stock_chart
from os import path
import stock_data


# Main Menu
def main_menu(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("=== Stock Analyzer ===")
        print("1 - Manage Stocks (Add, Update, Delete, List)")
        print("2 - Add Daily Stock Data (Date, Price, Volume)")
        print("3 - Show Report")
        print("4 - Show Chart")
        print("5 - Manage Data (Save, Load, Retrieve)")
        print("0 - Exit Program")
        option = input("Enter Menu Option: ")
        while option not in ["1","2","3","4","5","0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("=== Stock Analyzer ===")
            print("1 - Manage Stocks (Add, Update, Delete, List)")
            print("2 - Add Daily Stock Data (Date, Price, Volume)")
            print("3 - Show Report")
            print("4 - Show Chart")
            print("5 - Manage Data (Save, Load, Retrieve)")
            print("0 - Exit Program")
            option = input("Enter Menu Option: ")
        if option == "1":
            manage_stocks(stock_list)
        elif option == "2":
            add_stock_data(stock_list)
        elif option == "3":
            display_report(stock_list)
        elif option == "4":
            display_chart(stock_list)
        elif option == "5":
            manage_data(stock_list)
        else:
            clear_screen()
            print("Goodbye")

# Manage Stocks
def manage_stocks(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("=== Manage Stocks ===")
        print("1 - Add Stock")
        print("2 - Update Shares")
        print("3 - Delete Stock")
        print("4 - List Stocks")
        print("0 - Exit Manage Stocks")
        option = input("Enter Menu Option: ")
        while option not in ["1","2","3","4","0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("1 - Add Stock")
            print("2 - Update Shares")
            print("3 - Delete Stock")
            print("4 - List Stocks")
            print("0 - Exit Manage Stocks")
            option = input("Enter Menu Option: ")
        if option == "1":
            add_stock(stock_list)
        elif option == "2":
            update_shares(stock_list)
        elif option == "3":
            delete_stock(stock_list)
        elif option == "4":
            list_stocks(stock_list)
        else:
            print("Returning to Main Menu")

# Add new stock to track
def add_stock(stock_list):
    option = ""
    while option != "0":
        print("== Add Stock ==")
        symbol = input("Enter Ticker Symbol: ").strip().upper()
        name = input("Enter Company Name: ").strip()
        shares_in = input("Enter Number of Shares: ").strip()
        try:
            shares = float(shares_in)
            stock_list.append(Stock(symbol,name,shares))
            print("Stock Added - Enter to Add Another Stock or 0 to Stop:", end="")
        except:
            print("*** Invalid shares entry - Try again ***")
            print("Enter to Add Another Stock or 0 to Stop:", end="")
        option = input().strip()
        
# Buy or Sell Shares Menu
def update_shares(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("== Update Shares ==")
        print("1 - Buy Shares")
        print("2 - Sell Shares")
        print("0 - Exit Update Shares")
        option = input("Enter Menu Option: ")
        if option == "1":
            buy_stock(stock_list)
        elif option == "2":
            sell_stock(stock_list)


# Buy Stocks (add to shares)
def buy_stock(stock_list):
    clear_screen()
    print("== Buy Shares ==")
    print("Stock List: [",end="")
    for stock in stock_list:
        print(stock.symbol,"",end="")
    print("]")
    symbol = input("Which stock do you want to buy?: ").strip().upper()
    qty = input("How many shares do you want to buy?: ").strip()
    try:
        qty_val = float(qty)
        for stock in stock_list:
            if stock.symbol == symbol:
                stock.buy(qty_val)
                break
        print("Shares Purchased")
    except:
        print("*** Invalid quantity ***")
    input("Press Enter to Continue")

# Sell Stocks (subtract from shares)
def sell_stock(stock_list):
    clear_screen()
    print("== Sell Shares ==")
    print("Stock List: [",end="")
    for stock in stock_list:
        print(stock.symbol,"",end="")
    print("]")
    symbol = input("Which stock do you want to sell?: ").strip().upper()
    qty = input("How many shares do you want to sell?: ").strip()
    try:
        qty_val = float(qty)
        for stock in stock_list:
            if stock.symbol == symbol:
                stock.sell(qty_val)
                break
        print("Shares Sold")
    except:
        print("*** Invalid quantity ***")
    input("Press Enter to Continue")

# Remove stock and all daily data
def delete_stock(stock_list):
    clear_screen()
    print("== Delete Stock ==")
    print("Stock List: [",end="")
    for stock in stock_list:
        print(stock.symbol,"",end="")
    print("]")
    symbol = input("Which stock do you want to delete?: ").strip().upper()
    stock_list[:] = [s for s in stock_list if s.symbol != symbol]
    print("Stock Deleted")
    input("Press Enter to Continue")


# List stocks being tracked
def list_stocks(stock_list):
    clear_screen()
    print("Stock List")
    print("SYMBOL\tNAME\tSHARES")
    for stock in stock_list:
        print(f"{stock.symbol}\t{stock.name}\t{stock.shares}")
    input("Press Enter to Continue")

# Add Daily Stock Data
def add_stock_data(stock_list):
    clear_screen()
    print("Add Daily Stock Data")
    print("Stock List: [",end="")
    for stock in stock_list:
        print(stock.symbol,"",end="")
    print("]")
    symbol = input("Which stock do you want to use?: ").strip().upper()
    print("Ready to add data for:",symbol)
    print("Enter Data Separated by Commas - Do Not use Spaces")
    print("Enter a Blank Line to quit")
    print("Enter Date,Price,Volume")
    print("Example: 8/28/20,47.85,10550")
    while True:
        entry = input("Enter Date,Price,Volume: ").strip()
        if entry == "":
            break
        try:
            date_str, price_str, vol_str = entry.split(",")
            day = datetime.strptime(date_str,"%m/%d/%y")
            price = float(price_str)
            vol = float(vol_str)
            for stock in stock_list:
                if stock.symbol == symbol:
                    stock.add_data(DailyData(day,price,vol))
                    break
        except:
            print("*** Invalid entry - try again ***")

# Display Report for All Stocks
def display_report(stock_data):
    clear_screen()
    print("=== Stock Report ===")
    for stock in stock_data:
        print(f"Report for: {stock.symbol} {stock.name}")
        print(f"Shares: {stock.shares}")
        if len(stock.DataList) == 0:
            print("*** No daily history.")
        else:
            total = 0
            for daily in stock.DataList:
                total += daily.close
            avg = total / len(stock.DataList)
            latest = stock.DataList[-1].close
            print(f"Avg close: {avg:.2f}")
            print(f"Latest close: {latest:.2f}")
        print("==================")
    input("Press Enter to continue")


  


# Display Chart
def display_chart(stock_list):
    print("Stock List: [",end="")
    for stock in stock_list:
        print(stock.symbol,"",end="")
    print("]")
    symbol = input("Which stock do you want to use?: ").strip().upper()
    display_stock_chart(stock_list,symbol)

# Manage Data Menu
def manage_data(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("=== Manage Data ===")
        print("1 - Save Data to Database")
        print("2 - Load Data from Database")
        print("3 - Retrieve Data from Web")
        print("4 - Import from CSV File")
        print("0 - Exit Manage Data")
        option = input("Enter Menu Option: ")
        if option == "1":
            stock_data.save_stock_data(stock_list)
            input("=== Data Saved ===\nPress Enter to continue")
        elif option == "2":
            stock_data.load_stock_data(stock_list)
            input("=== Data Loaded from Database ===\nPress Enter to Continue")
        elif option == "3":
            retrieve_from_web(stock_list)
        elif option == "4":
            import_csv(stock_list)


# Get stock price and volume history from Yahoo! Finance using Web Scraping
def retrieve_from_web(stock_list):
    clear_screen()
    print("=== Retrieving Stock Data from Yahoo! Finance ===")
    print("This will retrieve data from all stocks in your stock list.")
    dateFrom = input("Enter starting date: (MM/DD/YY): ").strip()
    dateTo = input("Enter ending date: (MM/DD/YY): ").strip()
    try:
        count = stock_data.retrieve_stock_web(dateFrom,dateTo,stock_list)
        print(f"Records Retrieved: {count}")
    except Exception as exc:
        print(f"Error retrieving data: {exc}")
    input("Press Enter to Continue")

# Import stock price and volume history from Yahoo! Finance using CSV Import
def import_csv(stock_list):
    clear_screen()
    print("=== Import CSV file from Yahoo! Finance ===")
    print("Stock list: [",end="")
    for stock in stock_list:
        print(stock.symbol,"",end="")
    print("]")

    symbol = input("Which stock do you want to use?: ").strip().upper()
    filename = input("Enter filename: ").strip()

    if symbol == "" or filename == "":
        input("Missing symbol or filename - Press Enter to Continue")
        return

    try:
        stock_data.import_stock_web_csv(stock_list,symbol,filename)
        print("CSV File Imported")
    except Exception as exc:
        print(f"Error importing CSV: {exc}")
    input("Press Enter to Continue")

# Begin program
def main():
    #check for database, create if not exists
    if path.exists("stocks.db") == False:
        stock_data.create_database()
    stock_list = []
    main_menu(stock_list)

# Program Starts Here
if __name__ == "__main__":
    # execute only if run as a stand-alone script
    main()