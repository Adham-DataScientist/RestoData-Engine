import pandas as pd 



def load_date(df):
    if df.endswith(".xlsx"):
        df=pd.read_excel(df)
        print("Download Excel")
    elif df.endswith(".csv"):
        df=pd.read_csv(df)  
        print("Download CSv")    
    else:
        print("No Download file")    
            
    return df    

def proccess_date (df):
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'])
        df["Year"] = df['Date'].dt.year
        df["Month"] = df['Date'].dt.month_name
        df["Day"] = df['Date'].dt.day_name
    elif 'Data' in df.columns:
        df['Data'] = pd.to_datetime(df['Data'])
        df["Year"] = df['Data'].dt.year
        df["Month"] = df['Data'].dt.month_name
        df["Day"] = df['Data'].dt.day_name
    return df    