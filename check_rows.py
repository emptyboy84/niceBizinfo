import pandas as pd

file_path = r"C:\Users\Administrator\Downloads\(데이터검증팀)실사 DB 취합_전달용_260720_배현명.xlsx"

# Read header and first 1020 rows
df = pd.read_excel(file_path, sheet_name='기업 정보', nrows=1018)

print(f"Loaded {len(df)} rows (Excel rows 2 to {len(df)+1})")

# Column 0 is 작성자
print("Unique authors up to row 1018:")
print(df.iloc[:, 0].value_counts(dropna=False))

# Filter 작성자 == '배현명'
df_bae = df[df.iloc[:, 0] == '배현명']
print(f"\nNumber of '배현명' rows up to row 1018: {len(df_bae)}")

# Let's also check all rows in sheet
df_all = pd.read_excel(file_path, sheet_name='기업 정보')
print(f"Total rows in entire sheet: {len(df_all)}")
df_all_bae = df_all[df_all.iloc[:, 0] == '배현명']
print(f"Total '배현명' rows in entire sheet: {len(df_all_bae)}")
print(f"Excel row numbers for 배현명 (first 20): {list(df_all_bae.index + 2)[:20]}")
print(f"Excel row numbers for 배현명 (up to 1018): {list(df_bae.index + 2)}")

out_path = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\bae_inspect.txt"
with open(out_path, "w", encoding="utf-8") as f:
    f.write(f"Total rows in sheet: {len(df_all)}\n")
    f.write(f"Total 배현명 rows: {len(df_all_bae)}\n")
    f.write(f"배현명 rows up to Excel row 1018: {len(df_bae)}\n\n")
    f.write("Rows up to 1018:\n")
    for idx, row in df_bae.iterrows():
        excel_row = idx + 2
        f.write(f"Row {excel_row}: 회사명={row.iloc[2]}, 사업자번호={row.iloc[3]}, 홈페이지={row.iloc[9]}, 업종대={row['업종_대']}, 업종중={row['업종_중']}, 업종소={row['업종_소']}\n")

print("Done check_rows")
