import pandas as pd

FILE_PATH = r"C:/Users/Lenovo/Desktop/lab1/Смирнова_Рабочий_Среднее_значение_зп_по_профобласти_Наука_образование.xlsx"

sheets_to_delete = [
    'vtoroi vprchik nyamnyam', 
    'vprchik nyam nyam', 
    'Источники',
]

excel_file = pd.ExcelFile(FILE_PATH)

print(f"Исходные листы: {excel_file.sheet_names}")

with pd.ExcelWriter('cleaned_file.xlsx', engine='openpyxl') as writer:
    for sheet_name in excel_file.sheet_names:
        if sheet_name not in sheets_to_delete:
            df = pd.read_excel(FILE_PATH, sheet_name=sheet_name)
            df.to_excel(writer, sheet_name=sheet_name, index=False)
            print(f"Сохранен: {sheet_name}")
        else:
            print(f"Удален: {sheet_name}")

print("Готово!")