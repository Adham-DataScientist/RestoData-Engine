import pandas as pd 
import time
import os  
import shutil 
def load_date(file_path):
    try :
        current_df =None 
        if file_path.endswith(".xlsx") or file_path.endswith('.xls'):
           current_df = pd.read_excel(file_path)
           print("download Excel")
        elif file_path.endswith(".csv"):
            current_df =pd.read_csv(file_path)
            print("Download CSV")
        else :
            print("No Selected file")
        return current_df     
    except Exception as a :
        print(f"Error in load data {a}")
        return None 
            
        
def Proccess_date(df):
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'], dayfirst=True , errors = 'coerce')
        df['Year'] =df['Date'].dt.year
        df['Month'] =df['Date'].dt.month
        df['Day'] =df['Date'].dt.day_name()
        return df
def setup_enviroment():
    folders=["Input" ,"Outpot","Archive"] 
    
    for file in folders:
        if not os.path.exists(file):
            os.makedirs(file)
            print("create files successfuly")
        else :
            print(f"alredy {file} file successfuly")
                  
def start_robot():
    while True :
        input_dir = "Input"
        archive_dir = "archive"
        
        file_path =os.listdir(input_dir)
        
        if len(file_path)>0:
            print(f"new files {file_path}")
            
            for file in file_path :
                current_file = os.path.join(input_dir , file)
                
                try :
                    if file.endswith('.csv'):
                        df =pd.read_csv(current_file)
                        print("Downloaded CSV")
                    elif file.endswith('.xlsx'):
                        df=pd.read_excel(current_file)
                        print("Downloaded Excel")
                    else : 
                        print("No Selected file ")
                        continue
                    
                    if not os.path.exists(archive_dir):
                        os.makedirs(archive_dir)
                    destination=os.path.join(archive_dir ,file )
                    shutil.move(current_file , destination)
                    print("تم ترحيل الملفات الى الأرشيف ")    
                    
                except Exception as a :
                    print(f"Error is file {a}")
            break
        else :
            print("لا يوجد ملفات جديده ")
            time.sleep(20)                
                                  
                   