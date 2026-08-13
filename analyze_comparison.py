import json
import pandas as pd

res_path = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\bizno_fetch_results.json"
with open(res_path, "r", encoding="utf-8") as f:
    results = json.load(f)

print(f"Total results loaded: {len(results)}")

comparison_list = []

for r in results:
    excel_row = r['excel_row']
    company = r['company']
    bizno = r['bizno']
    
    col_17 = str(r.get('col_17') or '').strip() # NICE BizINFO 업종
    col_47 = str(r.get('col_47') or '').strip() # 업종_대
    col_48 = str(r.get('col_48') or '').strip() # 업종_중
    col_49 = str(r.get('col_49') or '').strip() # 업종_소
    
    biz_uptae = str(r.get('bizno_uptae') or '').strip()
    biz_jongmok = str(r.get('bizno_jongmok') or '').strip()
    
    # Check match logic:
    # 1. Does BizNo 업태 match 업종_대?
    dae_match = (col_47 == biz_uptae) if (col_47 and biz_uptae) else (col_47 == biz_uptae)
    
    # 2. Is there any null/missing value in Excel 업종_대/중/소 or BizNo 업태/종목?
    has_null_excel = not (col_47 and col_48 and col_49) or col_47 == 'None' or col_48 == 'None' or col_49 == 'None'
    has_null_bizno = not (biz_uptae and biz_jongmok)
    
    comparison_list.append({
        'excel_row': excel_row,
        'company': company,
        'bizno': bizno,
        'col_17_NICE업종': col_17,
        'col_47_업종_대': col_47,
        'col_48_업종_중': col_48,
        'col_49_업종_소': col_49,
        'bizno_업태': biz_uptae,
        'bizno_종목': biz_jongmok,
        'dae_equal': dae_match,
        'has_null_excel': has_null_excel,
        'has_null_bizno': has_null_bizno
    })

df_comp = pd.DataFrame(comparison_list)

out_summary = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\detailed_comparison_report.txt"

with open(out_summary, "w", encoding="utf-8") as f:
    f.write("=== SUMMARY STATISTICS ===\n")
    f.write(f"Total target rows (배현명, Excel rows <= 1018): {len(df_comp)}\n")
    f.write(f"BizNo site existent: {len(df_comp)} (100%)\n")
    f.write(f"Excel 업종_대 == BizNo 업태 exact matches: {df_comp['dae_equal'].sum()}\n")
    f.write(f"Excel 업종_대 != BizNo 업태 mismatches: {(~df_comp['dae_equal']).sum()}\n")
    f.write(f"Rows with null/None in Excel 업종대/중/소: {df_comp['has_null_excel'].sum()}\n")
    f.write(f"Rows with null/None in BizNo 업태/종목: {df_comp['has_null_bizno'].sum()}\n\n")
    
    f.write("=== DETAILED COMPARISON TABLE ===\n")
    for item in comparison_list:
        f.write(f"Row {item['excel_row']} | {item['company']} (사업자번호: {item['bizno']})\n")
        f.write(f"  - 엑셀 업종_대: {item['col_47_업종_대']} | 중: {item['col_48_업종_중']} | 소: {item['col_49_업종_소']}\n")
        f.write(f"  - 엑셀 NICE BizINFO(업종): {item['col_17_NICE업종']}\n")
        f.write(f"  - 비즈노 업태: {item['bizno_업태']} | 종목: {item['bizno_종목']}\n")
        match_str = "일치" if item['dae_equal'] else "불일치"
        f.write(f"  - 대분류(업종_대 vs 비즈노 업태) 비교 결과: {match_str}\n")
        f.write("-" * 80 + "\n")

print("Done detailed comparison report")
