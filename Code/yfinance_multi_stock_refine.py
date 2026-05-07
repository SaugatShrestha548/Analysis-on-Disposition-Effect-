import pandas as pd
import tkinter as tk
from tkinter import filedialog

def filter(input_path, output_path, tickers = []):#this is for yes for filtering out the keyword which one want to find and refine
    '''Here input-path: is the path of the excel file you want to take and it should be grouped by stock data
        and output path is the file to save 
        ticker is the lsit of ticker given to this function'''
    while True:
        try:#as we dont know how many column i want to refine  so it is asking
            #as we can get error if it ios not an integer so using try-except
            ask = input("how many numbers columns do you want to refine:").strip()
            #here i got to get rid of the white spaces so strip  is used and then turned to int
            ask = int(ask)
            break
        except (ValueError , TypeError):#handling error
            print(f"pls enter number not any words or string")
    
    df = []
    words = []
    file_data = pd.read_excel(input_path, header = [0,1])
            #we are reading that input file from top to bottom 
            #now for date filtering
    date_data = file_data.iloc[:,[0]].copy()
    date_data.columns = ["Date"]
    date_data = date_data[date_data["Date"].astype(str).str.lower() != "date"]
    df.append(date_data)
    print(df)
    words.append("Date")
    for _ in range(ask):
        try :
            word = input(f"Enter the word which you want to extract the data of in columns of every stocks :")
            #then we are here for the word which i want to refine and get the data
            confirm = input("is it only numeric data or not. if yes then tyoe 'y' and if no , type 'n'")

            for ticker in tickers:
                words.append(f"{ticker}_{word}")             

                final_data = file_data[ticker]

             
                #Now this word_col is searching column of final_data and in that column it is searching the given word and
                #when the given word is found then next syntax terminate the loop 
                #and here col for col....... syntax is cool as col in the front of the for loop remeber or store value of the col in every loop
                word_col = next((col for col in final_data.columns if word.lower().strip() in str(col).lower().strip()), None)
                print(word_col)
                if not word_col:#if the the given word is not found then this will run
                    word_col = final_data.columns[0]#if no word is found as column then it is making the fisrt column as word_col
                    continue
                #now creating another variable to stored the extracted column
                extracted_data = final_data[[word_col]].copy()
                print(extracted_data)
                extracted_data.columns = [word]#renaming the column 
                
                if confirm.lower().strip() == 'y':
                    extracted_data[word] = pd.to_numeric(extracted_data[word], errors= 'coerce')
                #this is the syntax in which the pandas choose the value which has numeric and this error = 'coerce' is used for changing the non-numeric value to Nan forcibly
                
                
                print(extracted_data)

                #this reset_index helps us to reset the index so that the nan value is covered up to a new index and there will be no any unusual gaps
                df.append(extracted_data) 
                print(f"Successfully extracted data to: {output_path}")
        except Exception as e :
            print(f"unexpected error : {e}")

    if df:
      
        print(words)
        
        Final_df = pd.concat(df,axis=1,ignore_index=True)
        # This removes Row 0 because it has NaNs
        Final_df.dropna(inplace=True)
        Final_df.reset_index(drop=True, inplace=True)
        print(Final_df)
        Final_df.columns = words


        Final_df.to_excel(output_path, index = False)#obvisouly it is for converting that data frame into excel
            
        
    
def choose(tickers):
    try:
        asking = input("How many excel file data do you want to clean:").strip()
        asking = int(asking)
    except ValueError:
        print("pls only type numbers")
    j = 0
    while (j < asking): #here while choosing the file you should be careful because you need to choose different file so that you will extract data from panda in future without messing too much
    
    
        root = tk.Tk()
        root.withdraw()
        input_path = filedialog.askopenfilename(
            title = "Select the Excel file",
            filetypes = [("Excel file",".xlsx")]
        )
        output_path = filedialog.asksaveasfilename(
            title = "Select Location to save",
            filetypes = [("Excel file",".xlsx")]

        )
        if input_path and output_path:
            filter(input_path, output_path,tickers)
        j += 1
    req = input("Do you need the output file's path?y or n:")
    if req.lower().strip() == "y":
        return output_path
if __name__ == "__main__" :
    tickers = ['AAPL','GOOGL']
    choose(tickers)


    
        

