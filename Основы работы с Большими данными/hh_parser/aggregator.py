# aggregator.py
import pandas as pd
from config import regions, months


def build_final_csv(temp_folder="temp_results", output="hh_science_final.csv"):
    df_final = pd.DataFrame(index=list(regions.values()))

    for y, m in months:
        col = f"{y}-{m:02d}"
        month_csv = f"{temp_folder}/{col}.csv"

        df_m = pd.read_csv(month_csv).set_index("region")

        df_final[col] = df_m["avg_salary"]

    df_final.to_csv(output, encoding="utf-8-sig")
    print("Готов финальный файл:", output)