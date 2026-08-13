import openpyxl
import pandas as pd
import json

file_path = r"C:\Users\Administrator\Downloads\(데이터검증팀)실사 DB 취합_전달용_260720_배현명.xlsx"

wb = openpyxl.load_workbook(file_path, read_only=True, data_only=True)
print("Sheet names:", wb.sheetnames)

df = pd.read_excel(file_path, sheet_name=0)
print("Shape:", df.shape)
print("\nColumns:")
for i, col in enumerate(df.columns):
    print(f"Col {i}: {repr(col)}")

print("\nFirst 5 rows:")
print(df.head())
