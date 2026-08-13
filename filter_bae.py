import openpyxl

file_path = r"C:\Users\Administrator\Downloads\(데이터검증팀)실사 DB 취합_전달용_260720_배현명.xlsx"
wb = openpyxl.load_workbook(file_path, read_only=True, data_only=True)

print("Sheet names:", wb.sheetnames)

sheet = wb.worksheets[0]
print("Worksheet title:", sheet.title)

ae_rows = []
all_rows = []

for r_idx, row in enumerate(sheet.iter_rows(values_only=True), start=1):
    author = row[0] # 작성자 is Col 0 (A)
    all_rows.append((r_idx, author, row[2], row[3], row[17], row[47], row[48], row[49])) # r_idx, 작성자, 회사명, 사업자번호, Col 17, 업종_대, 업종_중, 업종_소
    if author == "배현명":
        ae_rows.append((r_idx, row))

print(f"Total rows in sheet: {len(all_rows)}")
print(f"Total rows with 작성자=='배현명': {len(ae_rows)}")

if ae_rows:
    print(f"First 배현명 row: excel row {ae_rows[0][0]}")
    print(f"Last 배현명 row: excel row {ae_rows[-1][0]}")

out_path = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\bae_rows.txt"
with open(out_path, "w", encoding="utf-8") as f:
    f.write(f"Total rows: {len(all_rows)}\n")
    f.write(f"배현명 rows count: {len(ae_rows)}\n\n")
    for r_idx, r in ae_rows:
        f.write(f"Excel Row {r_idx}: 작성자={r[0]}, 회사명={r[2]}, 사업자번호={r[3]}, NICEBizINFO업종(Col17)={r[17]}, 업종_대(Col47)={r[47]}, 업종_중(Col48)={r[48]}, 업종_소(Col49)={r[49]}\n")

print("Done filter script!")
