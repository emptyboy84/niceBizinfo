import json

with open(r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\bizno_ksic_clean_results.json", "r", encoding="utf-8") as f:
    results = json.load(f)

mismatches = []
ksic_mismatches = []
ksic_missing = []

for r in results:
    excel_row = r['excel_row']
    company = r['company']
    bizno = r['bizno']
    
    ex_dae = str(r.get('col_47') or '').strip()
    if ex_dae == 'None': ex_dae = ''
    ex_jung = str(r.get('col_48') or '').strip()
    if ex_jung == 'None': ex_jung = ''
    ex_so = str(r.get('col_49') or '').strip()
    if ex_so == 'None': ex_so = ''
    
    biz_dae = str(r.get('bizno_대분류') or '').strip()
    if biz_dae == 'None': biz_dae = ''
    biz_jung = str(r.get('bizno_중분류') or '').strip()
    if biz_jung == 'None': biz_jung = ''
    biz_so = str(r.get('bizno_소분류') or '').strip()
    if biz_so == 'None': biz_so = ''
    
    has_ksic = bool(r.get('bizno_has_ksic'))
    
    if not has_ksic:
        ksic_missing.append((excel_row, company, bizno, f"엑셀: {ex_dae}/{ex_jung}/{ex_so}"))
    else:
        if ex_dae != biz_dae or ex_jung != biz_jung or ex_so != biz_so:
            ksic_mismatches.append((excel_row, company, bizno, f"엑셀: {ex_dae}/{ex_jung}/{ex_so}", f"비즈노: {biz_dae}/{biz_jung}/{biz_so}"))

print("=== [비즈노 표준산업분류(대/중/소) 불일치 목록] ===")
if not ksic_mismatches:
    print("-> 엑셀과 비즈노 표준산업분류(대/중/소)가 불일치하는 행이 0건입니다! (모두 일치)")
else:
    for item in ksic_mismatches:
        print(f"엑셀행 {item[0]} | {item[1]} ({item[2]})\n  - {item[3]}\n  - {item[4]}")

print("\n=== [비즈노 홈택스 업태/종목 vs 엑셀 대분류 불일치 목록 (참고용)] ===")
uptae_mismatches = []
for r in results:
    excel_row = r['excel_row']
    company = r['company']
    bizno = r['bizno']
    ex_dae = str(r.get('col_47') or '').strip()
    biz_uptae = str(r.get('bizno_uptae') or '').strip()
    if ex_dae and biz_uptae and ex_dae != biz_uptae:
        uptae_mismatches.append((excel_row, company, bizno, ex_dae, biz_uptae))

print(f"총 {len(uptae_mismatches)}건 불일치:")
for item in uptae_mismatches[:15]: # Show first 15
    print(f"엑셀행 {item[0]} | {item[1]} ({item[2]}) | 엑셀업종대: '{item[3]}' != 비즈노업태: '{item[4]}'")
if len(uptae_mismatches) > 15:
    print(f"... 외 {len(uptae_mismatches)-15}건")
