import json
import pandas as pd

with open(r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\bizno_ksic_clean_results.json", "r", encoding="utf-8") as f:
    results = json.load(f)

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
    if biz_dae == 'None': biz_dae = ''
    biz_jung = str(r.get('bizno_중분류') or '').strip()
    if biz_jung == 'None': biz_jung = ''
    biz_so = str(r.get('bizno_소분류') or '').strip()
    if biz_so == 'None': biz_so = ''
    
    has_bizno_ksic = bool(r.get('bizno_has_ksic'))
    
    if not has_bizno_ksic:
        skipped_list.append({
            'excel_row': excel_row,
            'company': company,
            'bizno': bizno,
            'col_17': col_17,
            'ex_dae': ex_dae,
            'ex_jung': ex_jung,
            'ex_so': ex_so
        })
    else:
        match_dae = (ex_dae == biz_dae) if (ex_dae and biz_dae) else False
        match_jung = (ex_jung == biz_jung) if (ex_jung and biz_jung) else False
        match_so = (ex_so == biz_so) if (ex_so and biz_so) else False
        
        if match_dae and match_jung and match_so:
            match_code = "PERFECT"
            match_status = "✅ 완벽 일치 (대/중/소 모두 일치)"
        elif match_dae:
            match_code = "PARTIAL"
            match_status = "🟡 부분 일치 (대분류 일치, 중/소분류 상이)"
        else:
            match_code = "MISMATCH"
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
            'match_code': match_code,
            'match_status': match_status
        })

df_valid = pd.DataFrame(valid_list)
counts = df_valid['match_code'].value_counts()

perfect_cnt = counts.get('PERFECT', 0)
partial_cnt = counts.get('PARTIAL', 0)
mismatch_cnt = counts.get('MISMATCH', 0)
total_valid = len(valid_list)
total_skipped = len(skipped_list)
total_all = len(results)

print(f"Total Target Rows: {total_all}")
print(f"Skipped (No BizNo KSIC): {total_skipped}")
print(f"Compared (Has BizNo KSIC): {total_valid}")
print(f"  - Perfect Match: {perfect_cnt}")
print(f"  - Partial Match: {partial_cnt}")
print(f"  - Mismatch: {mismatch_cnt}")

artifact_path = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\bizno_ksic_clean_report.md"

with open(artifact_path, "w", encoding="utf-8") as f:
    f.write("# 배현명 담당 행 (행 702~1018) 비즈노(BizNo) 표준산업분류(대/중/소) 정밀 비교 보고서\n\n")
    f.write("> [!INFO]\n")
    f.write("> **대상 파일**: `(데이터검증팀)실사 DB 취합_전달용_260720_배현명.xlsx` (시트: `기업 정보`)\n")
    f.write(f"> **분석 조건**: `작성자 == '배현명'`, **엑셀 702행 ~ 1018행** (총 **{total_all}건** 중 비즈노 표준산업분류가 없는 **{total_skipped}건 스킵/제외**)\n\n")
    
    f.write("## 1. 요약 통계\n\n")
    f.write("| 구분 | 건수 | 비율 | 비고 |\n")
    f.write("| --- | --- | --- | --- |\n")
    f.write(f"| **전체 배현명 담당 행 (행 702~1018)** | **{total_all}건** | **100.0%** | 분석 대상 총 행 수 |\n")
    f.write(f"| ⏭️ **비즈노 표준산업분류(대/중/소) 정보 없음 (스킵)** | **{total_skipped}건** | **{total_skipped/total_all*100:.1f}%** | 비즈노 사이트에 표준산업분류 미기재 기업 |\n")
    f.write(f"| 🔍 **실제 비교 수행 기업** | **{total_valid}건** | **{total_valid/total_all*100:.1f}%** | 비즈노 표준산업분류가 존재하는 기업 |\n")
    f.write(f"| &nbsp;&nbsp; └ ✅ **완벽 일치 (대/중/소 모두 일치)** | **{perfect_cnt}건** | **{perfect_cnt/total_valid*100:.1f}%** *(비교군 기준)* | 엑셀과 비즈노의 대, 중, 소분류가 모두 동일 |\n")
    f.write(f"| &nbsp;&nbsp; └ 🟡 **부분 일치 (대분류 일치, 중/소분류 상이)** | **{partial_cnt}건** | **{partial_cnt/total_valid*100:.1f}%** *(비교군 기준)* | 대분류는 동일하나 중/소분류 띄어쓰기·표기 상이 |\n")
    f.write(f"| &nbsp;&nbsp; └ ❌ **불일치 (대분류 상이)** | **{mismatch_cnt}건** | **{mismatch_cnt/total_valid*100:.1f}%** *(비교군 기준)* | 대분류 자체가 서로 다름 |\n\n")
    
    f.write("> [!NOTE]\n")
    f.write("> - **제외/스킵 처리 (없는 건 넘기고)**: 비즈노(bizno.net) 상세 페이지에 표준산업분류(대분류/중분류/소분류) 항목이 기재되어 있지 않은 14개 기업은 검증 대상에서 스킵 처리하였습니다.\n")
    f.write("> - **부분 일치 예시**: 대분류 '도매 및 소매업'은 동일하나, 엑셀은 '소매업; 자동차 제외 / 무점포 소매업', 비즈노는 '소매업 / 무점포 소매업'으로 세부 문구가 약간 다른 경우 🟡 부분 일치로 분류하였습니다.\n\n")
    
    f.write("## 2. 엑셀 vs 비즈노 표준산업분류(대/중/소) 세부 비교 표 (비교 수행 104건)\n\n")
    f.write("| 엑셀행 | 회사명 | 사업자번호 | 엑셀 (업종_대 / 중 / 소) | 비즈노 표준산업분류 (대 / 중 / 소) | 비교 결과 |\n")
    f.write("| :---: | :--- | :---: | :--- | :--- | :---: |\n")
    
    for v in valid_list:
        ex_str = f"{v['ex_dae']} / {v['ex_jung']} / {v['ex_so']}".strip(" /")
        biz_str = f"{v['biz_dae']} / {v['biz_jung']} / {v['biz_so']}".strip(" /")
        f.write(f"| {v['excel_row']} | {v['company']} | `{v['bizno']}` | {ex_str} | {biz_str} | {v['match_status']} |\n")
        
    f.write("\n## 3. 스킵된 기업 목록 (비즈노 표준산업분류 미기재 14건)\n\n")
    f.write("| 엑셀행 | 회사명 | 사업자번호 | 엑셀 (업종_대 / 중 / 소) | 사유 |\n")
    f.write("| :---: | :--- | :---: | :--- | :--- |\n")
    for s in skipped_list:
        ex_str = f"{s['ex_dae']} / {s['ex_jung']} / {s['ex_so']}".strip(" /")
        f.write(f"| {s['excel_row']} | {s['company']} | `{s['bizno']}` | {ex_str} | 비즈노 사이트에 표준산업분류 미기재 |\n")

print("Report generated successfully!")
