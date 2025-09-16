import os

def read_files():
    return [f for f in os.listdir(os.environ.get('FOLDER_PATH')) if f.endswith(('.xls', '.xlsx', '.csv'))]