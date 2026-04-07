import json
import pandas as pd

# Load JSON data
file_path = "../data/raw_exchange_rates.json"

with open(file_path, "r") as file:
    data = json.load(file)

# Extract exchange rates
rates = data["rates"]

# Convert to DataFrame
df = pd.DataFrame(list(rates.items()), columns=["Currency", "Rate"])

# DATA CLEANING & VALIDATION
df = df.dropna()
df = df[df["Rate"] > 0]
df = df.sort_values(by="Rate", ascending=False)

# Export to Excel
output_path = "../reports/exchange_rate_report.xlsx"
df.to_excel(output_path, index=False)

print("Excel report successfully created at reports/exchange_rate_report.xlsx")
