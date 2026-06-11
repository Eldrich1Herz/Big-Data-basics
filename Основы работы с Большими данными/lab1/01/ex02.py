import pandas as pd
from ex00 import load_tables

tables = load_tables()

for name, df in tables.items():
    print(f"\nОписательная статистика: {name} ===")
    print(df.describe(include="all"))