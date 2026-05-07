import yfinance as yf
import pandas as pd 
import matplotlib.pyplot as plt
from datetime import datetime

def download_data(tickers):
    import module_importer as mi 
    mi.find_and_add_module("data_refine")
    import data_refine as dr
    tickers = ['GOOGL','AAPL']
    start_date = "2015-01-02"
    end_date = datetime.today()
    datas = yf.download(tickers, start= start_date, end = end_date,auto_adjust=False, group_by = "tickers")
    print(datas.head())
    datas.to_excel(r"C:\Users\BROTHER COMPUTER\Desktop\GIT_Project\Quant\Disposition Effect\Data\stocks.xlsx")
    return datas

download_data(tickers = ['GOOGL','AAPL'])
