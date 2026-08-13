import openpyxl

file_path = r"C:\Users\Administrator\Downloads\(데이터검증팀)실사 DB 취합_전달용_260720_배현명.xlsx"
wb = openpyxl.load_workbook(file_path, read_only=True, data_only=True)

out_file = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\sheet_details.txt"

with open(out_file, "w", encoding="utf-8") as f:
    f.write(f"All Sheets: {wb.sheetnames}\n\n")
    for s_name in wb.sheetnames:
        sheet = wb[s_name]
        f.write(f"=== Sheet: {s_name} ===\n")
        row_count = 0
        first_5 = []
        for r_idx, row in enumerate(sheet.iter_rows(values_only=True), start=1):
            row_count += 1
            if r_idx <= 5:
                first_5.append(row)
        f.write(f"Total Rows: {row_count}\n")
        if first_5:
            f.write(f"Header: {first_5[0]}\n")
            for i, r in enumerate(first_5[1:], start=2):
                f.write(f"Row {i}: {r[:10]}\n")
        f.write("\n")

print("Done sheet details")
