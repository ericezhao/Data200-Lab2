# Summary: This module contains the user interface and logic for a graphical user interface version of the stock manager program.

from datetime import datetime
from os import path
from tkinter import *
from tkinter import ttk
from tkinter import messagebox, simpledialog, filedialog
import csv
import stock_data
from stock_class import Stock, DailyData
from utilities import clear_screen, display_stock_chart, sortStocks, sortDailyData

class StockApp:
    def __init__(self):
        self.stock_list = []
        #check for database, create if not exists
        if path.exists("stocks.db") == False:
            stock_data.create_database()

 # This section creates the user interface

        # Create Window
        self.root = Tk()
        self.root.title("(myname) Stock Manager") #Replace with a suitable name for your program


        # Add Menubar
        self.menubar = Menu(self.root)

        # Add File Menu
        fileMenu = Menu(self.menubar, tearoff=0)
        fileMenu.add_command(label="Load", command=self.load)
        fileMenu.add_command(label="Save", command=self.save)
        fileMenu.add_separator()
        fileMenu.add_command(label="Exit", command=self.root.quit)
        self.menubar.add_cascade(label="File", menu=fileMenu)


        # Add Web Menu 
        webMenu = Menu(self.menubar, tearoff=0)
        webMenu.add_command(label="Retrieve data", command=self.scrape_web_data)
        webMenu.add_command(label="Import CSV from Yahoo! Finance", command=self.importCSV_web_data)
        self.menubar.add_cascade(label="Web", menu=webMenu)


        # Add Chart Menu
        chartMenu = Menu(self.menubar, tearoff=0)
        chartMenu.add_command(label="Show chart", command=self.display_chart)
        self.menubar.add_cascade(label="Chart", menu=chartMenu)
 

        # Add menus to window       
        self.root.config(menu=self.menubar)


        # Add heading information
        self.headingLabel = Label(self.root,text="Stock Manager",font=("georgia",16))
        self.headingLabel.pack(pady=5)

        

        # Add stock list
        listFrame = Frame(self.root)
        listFrame.pack(side=LEFT, padx=10, pady=10, fill=Y)
        Label(listFrame,text="Stocks").pack()
        self.stockList = Listbox(listFrame,height=15,width=15)
        self.stockList.pack(side=LEFT,fill=Y)
        self.stockList.bind('<<ListboxSelect>>', self.update_data)
        listScroll = Scrollbar(listFrame)
        listScroll.pack(side=RIGHT, fill=Y)
        self.stockList.config(yscrollcommand=listScroll.set)
        listScroll.config(command=self.stockList.yview)

        
        
        # Add Tabs
        self.tabControl = ttk.Notebook(self.root)
        self.mainTab = Frame(self.tabControl)
        self.historyTab = Frame(self.tabControl)
        self.reportTab = Frame(self.tabControl)
        self.tabControl.add(self.mainTab, text='Main')
        self.tabControl.add(self.historyTab, text='History')
        self.tabControl.add(self.reportTab, text='Report')
        self.tabControl.pack(expand=1, fill=BOTH)
 
        

        # Set Up Main Tab
        mainTop = Frame(self.mainTab)
        mainTop.pack(pady=5)
        Label(mainTop,text="Add stock").grid(row=0,column=0,columnspan=2,sticky=W)
        Label(mainTop,text="Symbol").grid(row=1,column=0,sticky=E)
        self.addSymbolEntry = Entry(mainTop)
        self.addSymbolEntry.grid(row=1,column=1)
        Label(mainTop,text="Name").grid(row=2,column=0,sticky=E)
        self.addNameEntry = Entry(mainTop)
        self.addNameEntry.grid(row=2,column=1)
        Label(mainTop,text="Shares").grid(row=3,column=0,sticky=E)
        self.addSharesEntry = Entry(mainTop)
        self.addSharesEntry.grid(row=3,column=1)
        Button(mainTop,text="Add stock",command=self.add_stock).grid(row=4,column=0,columnspan=2,pady=4)

        mainMid = Frame(self.mainTab)
        mainMid.pack(pady=10)
        Label(mainMid,text="Update shares").grid(row=0,column=0,columnspan=2,sticky=W)
        self.updateSharesEntry = Entry(mainMid)
        self.updateSharesEntry.grid(row=1,column=0,columnspan=2)
        Button(mainMid,text="Buy",command=self.buy_shares,width=10).grid(row=2,column=0,pady=3)
        Button(mainMid,text="Sell",command=self.sell_shares,width=10).grid(row=2,column=1,pady=3)
        Button(mainMid,text="Delete stock",command=self.delete_stock,width=22).grid(row=3,column=0,columnspan=2,pady=3)


        # Setup History Tab
        self.dailyDataList = Text(self.historyTab,width=40,height=15)
        self.dailyDataList.pack(side=LEFT,fill=BOTH,expand=True,padx=5,pady=5)
        historyScroll = Scrollbar(self.historyTab)
        historyScroll.pack(side=RIGHT,fill=Y)
        self.dailyDataList.config(yscrollcommand=historyScroll.set)
        historyScroll.config(command=self.dailyDataList.yview)
        
        
        # Setup Report Tab
        self.stockReport = Text(self.reportTab,width=40,height=15)
        self.stockReport.pack(side=LEFT,fill=BOTH,expand=True,padx=5,pady=5)
        reportScroll = Scrollbar(self.reportTab)
        reportScroll.pack(side=RIGHT,fill=Y)
        self.stockReport.config(yscrollcommand=reportScroll.set)
        reportScroll.config(command=self.stockReport.yview)


        ## Call MainLoop
        self.root.mainloop()

# This section provides the functionality
       
    # Load stocks and history from database.
    def load(self):
        self.stockList.delete(0,END)
        stock_data.load_stock_data(self.stock_list)
        sortStocks(self.stock_list)
        for stock in self.stock_list:
            self.stockList.insert(END,stock.symbol)
        messagebox.showinfo("Load Data","Data Loaded")

    # Save stocks and history to database.
    def save(self):
        stock_data.save_stock_data(self.stock_list)
        messagebox.showinfo("Save Data","Data Saved")

    # Refresh history and report tabs
    def update_data(self, evt):
        self.display_stock_data()

    # Display stock price and volume history.
    def display_stock_data(self):
        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                self.headingLabel['text'] = stock.name + " - " + str(stock.shares) + " Shares"
                self.dailyDataList.delete("1.0",END)
                self.stockReport.delete("1.0",END)
                self.dailyDataList.insert(END,"- Date -   - Price -   - Volume -\n")
                self.dailyDataList.insert(END,"=================================\n")
                for daily_data in stock.DataList:
                    row = daily_data.date.strftime("%m/%d/%y") + "   " +  '${:0,.2f}'.format(daily_data.close) + "   " + str(daily_data.volume) + "\n"
                    self.dailyDataList.insert(END,row)

                #display report
                self.stockReport.delete("1.0",END)
                self.stockReport.insert(END,f"Report for: {stock.symbol} {stock.name}\n")
                self.stockReport.insert(END,f"Shares: {stock.shares}\n")
                if len(stock.DataList) == 0:
                    self.stockReport.insert(END,"No daily history.\n")
                else:
                    avg = sum([d.close for d in stock.DataList]) / len(stock.DataList)
                    latest = stock.DataList[-1].close
                    self.stockReport.insert(END,f"Average Close: {avg:.2f}\n")
                    self.stockReport.insert(END,f"Latest Close: {latest:.2f}\n")

                    

    
    # Add new stock to track.
    def add_stock(self):
        new_stock = Stock(self.addSymbolEntry.get(),self.addNameEntry.get(),float(str(self.addSharesEntry.get())))
        self.stock_list.append(new_stock)
        self.stockList.insert(END,self.addSymbolEntry.get())
        self.addSymbolEntry.delete(0,END)
        self.addNameEntry.delete(0,END)
        self.addSharesEntry.delete(0,END)

    # Buy shares of stock.
    def buy_shares(self):
        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                stock.buy(float(self.updateSharesEntry.get()))
                self.headingLabel['text'] = stock.name + " - " + str(stock.shares) + " Shares"
        messagebox.showinfo("Buy Shares","Shares Purchased")
        self.updateSharesEntry.delete(0,END)

    # Sell shares of stock.
    def sell_shares(self):
        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                stock.sell(float(self.updateSharesEntry.get()))
                self.headingLabel['text'] = stock.name + " - " + str(stock.shares) + " Shares"
        messagebox.showinfo("Sell Shares","Shares Sold")
        self.updateSharesEntry.delete(0,END)

    # Remove stock and all history from being tracked.
    def delete_stock(self):
       if not self.stockList.curselection():
           return
       symbol = self.stockList.get(self.stockList.curselection())
       self.stock_list = [s for s in self.stock_list if s.symbol != symbol]
       # refresh listbox
       self.stockList.delete(0,END)
       for stock in self.stock_list:
           self.stockList.insert(END,stock.symbol)
       self.headingLabel['text'] = "Stock Manager"
       self.dailyDataList.delete("1.0",END)
       self.stockReport.delete("1.0",END)
       messagebox.showinfo("Delete stock",f"{symbol} deleted")

    # Get data from web scraping.
    def scrape_web_data(self):
        dateFrom = simpledialog.askstring("Starting Date","Enter Starting Date (m/d/yy)")
        dateTo = simpledialog.askstring("Ending Date","Enter Ending Date (m/d/yy")
        try:
            stock_data.retrieve_stock_web(dateFrom,dateTo,self.stock_list)
        except:
            messagebox.showerror("Cannot Get Data from Web","Check Path for Chrome Driver")
            return
        self.display_stock_data()
        messagebox.showinfo("Get Data From Web","Data Retrieved")

    # Import CSV stock history file.
    def importCSV_web_data(self):
        symbol = self.stockList.get(self.stockList.curselection())
        filename = filedialog.askopenfilename(title="Select " + symbol + " File to Import",filetypes=[('Yahoo Finance! CSV','*.csv')])
        if filename != "":
            stock_data.import_stock_web_csv(self.stock_list,symbol,filename)
            self.display_stock_data()
            messagebox.showinfo("Import Complete",symbol + "Import Complete")   
    
    # Display stock price chart.
    def display_chart(self):
        symbol = self.stockList.get(self.stockList.curselection())
        display_stock_chart(self.stock_list,symbol)


def main():
        app = StockApp()
        

if __name__ == "__main__":
    # execute only if run as a script
    main()