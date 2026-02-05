import tkinter as tk 
import pandas as pd 
from tkinter import filedialog 
import os 
import matplotlib.pyplot as plt 
from functions4 import load_date , Proccess_date


def main ():
    
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost" , True)
    
    
    file_path = filedialog.askopenfilename(
        title = "Select file " ,
        filetypes= [("CSV file"  ,".csv"),("Excel file", "*.xlsx *.xls")]
    )
    if file_path :
        df = load_date(file_path)
        Proccess_date(df)  
        if df is not None :
            print(df.head())
            print(df.info())
            print(df.describe())
        else :
            print ("could not read the data")
            
            
        
            
       
    
        df['Total_salse'] =df['Price'] * df['Quantity']
        
                
        plt.figure(figsize=(8,4))
        Top_Performer =df.groupby('Product')['Total_salse'].sum().sort_values(ascending=False).plot(kind="bar")
        print(f"Top Performers by Product: {Top_Performer}")
        plt.savefig('Charts/products_sales.png') 
        plt.title("Total Sales by Product")
        plt.show()
        
        plt.figure(figsize=(8,4))
        Weekend_Analysis =df.groupby('Day')['Total_salse'].sum().astype(int).plot(kind="bar" ,  color =['green' , 'blue' , 'red' , 'orange', 'black',"yellow" , "pink"])
        print(f"\n Top Performers by Day: \n {Weekend_Analysis} \n")
        plt.savefig('Charts/daily_sales.png')  
        plt.title("Sales Trend by Day")  
        plt.show()
        
        plt.figure(figsize=(8,4))
        City_Sales_Gap = df.groupby('City')['Total_salse'].sum().plot(kind="barh" , color = "teal")
        print(f"\n Sales Gap by City: \n {City_Sales_Gap} \n")
        plt.savefig('Charts/city_sales.png')   
        plt.title("Sales Gap by City") 
        plt.show()
        
        
        output_file = os.path.join('Outpot', 'Final_Business_Report.xlsx')
        with pd.ExcelWriter(output_file) as writer:
            df.to_excel(writer, sheet_name='Cleaned_Data', index=False)
            summary = df.groupby('Product')['Total_salse'].agg(['sum', 'mean', 'count'])
            summary.to_excel(writer, sheet_name='Executive_Summary')
            print(f"✅ Project completed! Report saved in: {output_file}")
    
     
    if not os.path.exists('Charts'):
        os.makedirs('Charts')

    
if __name__ == "__main__":
    main()    

