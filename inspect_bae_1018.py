import json

cache_path = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\excel_cache_1018.json"
with open(cache_path, "r", encoding="utf-8") as f:
    rows = json.load(f)

bae_rows = []
for item in rows:
    r_idx = item['excel_row']
    data = item['data']
    author = data.get('0') # Col A: 작성자
    if author == '배현명':
        bae_rows.append((r_idx, data))

print(f"Total '배현명' rows up to Excel row 1018: {len(bae_rows)}")

out_path = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\bae_1018_summary.txt"
with open(out_path, "w", encoding="utf-8") as f:
    f.write(f"Total '배현명' rows up to row 1018: {len(bae_rows)}\n\n")
    for r_idx, d in bae_rows:
        f.write(f"Excel Row {r_idx}: 회사명={d.get('2')}, 사업자번호={d.get('3')}, 업종(Col17)={d.get('17')}, 업종_대(Col47)={d.get('47')}, 업종_중(Col48)={d.get('48')}, 업종_소(Col49)={d.get('49')}\n")

print("Saved bae_1018_summary.txt")
