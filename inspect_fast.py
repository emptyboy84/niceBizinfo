import openpyxl

file_path = r"C:\Users\Administrator\Downloads\(데이터검증팀)실사 DB 취합_전달용_260720_배현명.xlsx"
wb = openpyxl.load_workbook(file_path, read_only=True, data_only=True)

sheet = wb.active
print(f"Active Sheet Name: {sheet.title}")

out_path = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\quick_headers.txt"

with open(out_path, "w", encoding="utf-8") as f:
    for row_idx, row in enumerate(sheet.iter_rows(values_only=True), start=1):
        if row_idx == 1:
            f.write(f"Headers (Row 1):\n")
            for c_idx, val in enumerate(row):
                f.write(f"Col {c_idx} ({openpyxl.utils.get_column_letter(c_idx+1)}): {val}\n")
        elif row_idx <= 10:
            f.write(f"\nRow {row_idx}:\n")
            for c_idx, val in enumerate(row):
                if val is not None:
                    f.write(f"  Col {c_idx} ({openpyxl.utils.get_column_letter(c_idx+1)}): {val}\n")
        elif row_idx > 20:
            f.write(f"\n... Stopped at row {row_idx}\n")
            break

print("Done streaming inspection!")
