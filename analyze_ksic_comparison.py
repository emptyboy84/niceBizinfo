import json
import pandas as pd

with open(r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\bizno_ksic_results.json", "r", encoding="utf-8") as f:
    results = json.load(f)

print(f"Total target rows: {len(results)}")

valid_list = []
skipped_list = []

for r in results:
    excel_row = r['excel_row']
    company = r['company']
    bizno = r['bizno']
    
    col_17 = str(r.get('col_17') or '').strip()
    if col_17 == 'None': col_17 = ''
    
    # Excel columns
    ex_dae = str(r.get('col_47') or '').strip()
    if ex_dae == 'None': ex_dae = ''
    ex_jung = str(r.get('col_48') or '').strip()
    if ex_jung == 'None': ex_jung = ''
    ex_so = str(r.get('col_49') or '').strip()
    if ex_so == 'None': ex_so = ''
    
    # BizNo KSIC columns
    biz_dae = str(r.get('bizno_대분류') or '').strip()
    biz_jung = str(r.get('bizno_중분류') or '').strip()
    biz_so = str(r.get('bizno_소분류') or '').strip()
    
    has_bizno_ksic = bool(biz_dae or biz_jung or biz_so)
    
    if not has_bizno_ksic:
        skipped_list.append({
            'excel_row': excel_row,
            'company': company,
            'bizno': bizno,
            'col_17': col_17,
            'ex_dae': ex_dae,
            'ex_jung': ex_jung,
            'ex_so': ex_so,
            'reason': '비즈노 사이트에 표준산업분류(대/중/소) 정보 없음'
        })
    else:
        # Match evaluations
        match_dae = (ex_dae == biz_dae) if (ex_dae and biz_dae) else False
        match_jung = (ex_jung == biz_jung) if (ex_jung and biz_jung) else False
        match_so = (ex_so == biz_so) if (ex_so and biz_so) else False
        
        if match_dae and match_jung and match_so:
            match_status = "✅ 완벽 일치 (대/중/소 전체)"
        elif match_dae:
            match_status = "🟡 부분 일치 (대분류 일치, 중/소분류 상이)"
        else:
            match_status = "❌ 불일치 (대분류 상이)"
            
        valid_list.append({
            'excel_row': excel_row,
            'company': company,
            'bizno': bizno,
            'col_17': col_17,
            'ex_dae': ex_dae,
            'ex_jung': ex_jung,
            'ex_so': ex_so,
            'biz_dae': biz_dae,
            'biz_jung': biz_jung,
            'biz_so': biz_so,
            'match_dae': match_dae,
            'match_jung': match_jung,
            'match_so': match_so,
            'match_status': match_status
        })

print(f"Skipped (No BizNo KSIC): {len(skipped_list)}")
print(f"Compared (Has BizNo KSIC): {len(valid_list)}")

df_valid = pd.DataFrame(valid_list)
print("\nMatch Status Counts:")
print(df_valid['match_status'].value_counts())

out_summary = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\ksic_comparison_summary.txt"
with open(out_summary, "w", encoding="utf-8") as f:
    f.write(f"Total target rows (배현명, Excel rows <= 1018): {len(results)}\n")
    f.write(f"Skipped (No BizNo KSIC): {len(skipped_list)}\n")
    f.write(f"Compared (Has BizNo KSIC): {len(valid_list)}\n\n")
    
    f.write("=== SKIPPED LIST ===\n")
    for s in skipped_list:
        f.write(f"Row {s['excel_row']} | {s['company']} ({s['bizno']}) | 엑셀: {s['ex_dae']}/{s['ex_jung']}/{s['ex_so']}\n")
        
    f.write("\n=== VALID COMPARED LIST ===\n")
    for v in valid_list:
        f.write(f"Row {v['excel_row']} | {v['company']} ({v['bizno']}) -> {v['match_status']}\n")
        f.write(f"  - 엑셀: {v['ex_dae']} / {v['ex_jung']} / {v['ex_so']}\n")
        f.write(f"  - 비즈노: {v['biz_dae']} / {v['biz_jung']} / {v['biz_so']}\n")

print("Done ksic comparison summary")
