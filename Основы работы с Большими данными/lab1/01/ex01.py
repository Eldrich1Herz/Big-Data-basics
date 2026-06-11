import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from nltk.metrics import edit_distance
from ex00 import load_tables

tables = load_tables()

for name, df in tables.items():
    print(f"\n=== Лист: {name} ===")

    df.columns = df.columns.map(str)

    print("Проверка пропусков:")
    print(df.isna().sum())

    for col in df.columns:
        missing = df[col].isnull()
        num_missing = missing.sum()

        if num_missing > 0:
            df[f"{col}_ismissing"] = missing
            print(f" -> создан индикатор пропусков для: {col}")

    ismissing_cols = [str (c) for c in df.columns if 'ismissing' in str (c)]
    df['num_missing'] = df[ismissing_cols].sum(axis=1)

    missing_counts = df['num_missing'].value_counts().reset_index()
    missing_counts.columns = ['num_missing', 'count']
    missing_counts = missing_counts.sort_values(by='num_missing')

    ax = missing_counts.plot.bar(
        x='num_missing',
        y='count',
        title=f"Гистограмма пропусков — {name}",
        legend=False
    )
    ax.set_xlabel("Количество пропусков в строке")
    ax.set_ylabel("Число строк")
    plt.show()

    df_numeric = df.select_dtypes(include=[np.number])
    for col in df_numeric.columns:
        missing = df[col].isnull()
        if missing.sum() > 0:
            df[f"{col}_ismissing"] = missing
            med = df[col].median()
            df[col] = df[col].fillna(med)
            print(f" -> числовой признак {col} заполнен медианой")
            
    df_non_numeric = df.select_dtypes(exclude=[np.number])
    for col in df_non_numeric.columns:
        missing = df[col].isnull()
        if missing.sum() > 0:
            df[f"{col}_ismissing"] = missing
            top = df[col].describe()['top']
            df[col] = df[col].fillna(top)
            print(f" -> категориальный признак {col} заполнен модой")

    print(f"Готово: качество данных обработано для листа {name}")