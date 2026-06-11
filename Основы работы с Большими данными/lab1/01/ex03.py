import matplotlib.pyplot as plt
import pandas as pd
from ex00 import load_tables

tables = load_tables()

for name, df in tables.items():
    num_df = df.select_dtypes(include=['number'])

    if num_df.empty:
        continue

    print(f"\nГистограммы: {name} ===")
    num_df.hist(figsize=(12, 8))
    plt.suptitle(f"Гистограммы — {name}")
    plt.show()

    print(f"\nBoxplot: {name} ===")
    num_df.plot(kind='box', figsize=(10, 5), title=f"Boxplot — {name}")
    plt.show()