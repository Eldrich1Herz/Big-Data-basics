# runner.py
import os
import pandas as pd
from config import regions, months
from hh_api import load_month_data, extract_salary
from aggregator import build_final_csv

os.makedirs("temp_results", exist_ok=True)

print("ПАРСЕР ЗАПУЩЕН")

for year, month in months:
    col = f"{year}-{month:02d}"
    out_file = f"temp_results/{col}.csv"

    if os.path.exists(out_file):
        print(f"{col}: уже есть -> пропуск")
        continue

    rows = []
    print(f"\n=== {col} ===")

    for area_id, region_name in regions.items():
        print(f"  -> {region_name}")

        items = load_month_data(year, month, area_id)
        salaries = [extract_salary(i) for i in items if extract_salary(i)]
        avg_salary = sum(salaries) / len(salaries) if salaries else None

        rows.append({
            "region": region_name,
            "year": year,
            "month": month,
            "avg_salary": avg_salary
        })

    pd.DataFrame(rows).to_csv(out_file, index=False, encoding="utf-8-sig")

print("\nСборка итогового файла")
build_final_csv()

print("\nГОТОВО")