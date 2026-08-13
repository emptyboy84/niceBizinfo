import json
import sys

# Reconfigure stdout to UTF-8
sys.stdout.reconfigure(encoding='utf-8')

with open(r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\bizno_ksic_clean_results.json", "r", encoding="utf-8") as f:
    results = json.load(f)

valid_rows = []
for r in results:
    if not r.get('bizno_has_ksic'):
        continue
    excel_row = r['excel_row']
    company = r['company']
    bizno = r['bizno']
    
    biz_dae = str(r.get('bizno_대분류') or '').strip()
    if biz_dae == 'None': biz_dae = ''
    biz_jung = str(r.get('bizno_중분류') or '').strip()
    if biz_jung == 'None': biz_jung = ''
    biz_so = str(r.get('bizno_소분류') or '').strip()
    if biz_so == 'None': biz_so = ''
    
    ex_dae = str(r.get('col_47') or '').strip()
    if ex_dae == 'None': ex_dae = ''
    ex_jung = str(r.get('col_48') or '').strip()
    if ex_jung == 'None': ex_jung = ''
    ex_so = str(r.get('col_49') or '').strip()
    if ex_so == 'None': ex_so = ''
    
    valid_rows.append({
        'excel_row': excel_row,
        'company': company,
        'bizno': bizno,
        'biz_dae': biz_dae,
        'biz_jung': biz_jung,
        'biz_so': biz_so,
        'ex_dae': ex_dae,
        'ex_jung': ex_jung,
        'ex_so': ex_so
    })

artifact_path = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\bizno_show_as_is_report.md"

with open(artifact_path, "w", encoding="utf-8") as f:
    f.write("# 비즈노(BizNo) 사이트 표기 대/중/소분류 현황 보고서 (총 104건)\n\n")
    f.write("> [!INFO]\n")
    f.write("> **조건**: `작성자 == '배현명'` (엑셀 702행~1018행) 중 **비즈노 사이트에 대/중/소분류가 표기된 104개 기업**\n")
    f.write("> *(비즈노 사이트에 표준산업분류 대/중/소 정보가 없는 14개 기업 제외)*\n\n")
    
    f.write("| 엑셀행 | 회사명 | 사업자번호 | 비즈노 대분류 | 비즈노 중분류 | 비즈노 소분류 |\n")
    f.write("| :---: | :--- | :---: | :--- | :--- | :--- |\n")
    
    for v in valid_rows:
        f.write(f"| {v['excel_row']} | {v['company']} | `{v['bizno']}` | {v['biz_dae']} | {v['biz_jung']} | {v['biz_so']} |\n")

print(f"Generated {artifact_path} successfully. Total valid rows: {len(valid_rows)}")
