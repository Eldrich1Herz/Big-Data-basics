import pandas as pd

FILE_PATH = "C:/Users/Lenovo/Desktop/lab1/Смирнова_Рабочий_Среднее_значение_зп_по_профобласти_Наука_образование.xlsx"

def load_tables():
    tables = pd.read_excel(FILE_PATH, sheet_name=None)
    print("Загружены листы:", list(tables.keys()))
    return tables

if __name__ == "__main__":
    load_tables()