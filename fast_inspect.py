import openpyxl

file_path = r"C:\Users\Administrator\Downloads\(데이터검증팀)실사 DB 취합_전달용_260720_배현명.xlsx"
wb = openpyxl.load_workbook(file_path, read_only=True, data_only=True)

with open(r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\output.txt", "w", encoding="utf-8") as f:
    f.write(f"Sheets: {wb.sheetnames}\n")
    sheet = wb.active
    f.write(f"Active Sheet: {sheet.title}\n")
    
    rows = list(sheet.iter_rows(values_only=True))
    f.write(f"Total rows: {len(rows)}\n")
    
    headers = rows[0]
    f.write("\n--- Headers (Row 1) ---\n")
    for idx, h in enumerate(headers):
        f.write(f"Col {idx} ({openpyxl.utils.get_column_letter(idx+1)}): {h}\n")
        
    f.write("\n--- Sample Rows (2 to 10) ---\n")
    for r_idx in range(1, min(10, len(rows))):
        f.write(f"Row {r_idx+1}: {rows[r_idx]}\n")

print("Done fast inspect")
