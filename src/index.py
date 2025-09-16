from services.read_files import read_files
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()


def server(): 
    print("Script is running")
    files = read_files()

    print(files)

    for file_name in files:

        file_path = os.path.join(os.environ.get('FOLDER_PATH'), file_name)

        try:
            if file_name.endswith(('.xls', '.xlsx')):
                df = pd.read_excel(file_path, engine='openpyxl')  
            elif file_name.endswith('.csv'):
                df = pd.read_csv(file_path, encoding='utf-8')  
            print(f'\nArquivo: {file_name}')
            print(df)
        except Exception as e:
            print(f'Erro ao ler {file_name}: {e}')

server()