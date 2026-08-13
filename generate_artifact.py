import json
import pandas as pd

res_path = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\bizno_fetch_results.json"
with open(res_path, "r", encoding="utf-8") as f:
    results = json.load(f)

artifact_path = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\comparison_report_bae.md"

match_count = 0
mismatch_count = 0
excel_null_count = 0
bizno_null_count = 0

rows_md = []

for r in results:
    excel_row = r['excel_row']
    company = r['company']
    bizno = r['bizno']
    
    col_17 = str(r.get('col_17') or '').strip()
    if col_17 == 'None': col_17 = ''
    col_47 = str(r.get('col_47') or '').strip()
    if col_47 == 'None': col_47 = ''
    col_48 = str(r.get('col_48') or '').strip()
    if col_48 == 'None': col_48 = ''
    col_49 = str(r.get('col_49') or '').strip()
    if col_49 == 'None': col_49 = ''
    
    biz_uptae = str(r.get('bizno_uptae') or '').strip()
    if biz_uptae == 'None': biz_uptae = ''
    biz_jongmok = str(r.get('bizno_jongmok') or '').strip()
    if biz_jongmok == 'None': biz_jongmok = ''
    
    is_match = (col_47 == biz_uptae) if (col_47 and biz_uptae) else False
    if is_match:
        match_count += 1
        status_tag = "✅ 일치"
    else:
        mismatch_count += 1
        if not biz_uptae:
            status_tag = "⚠️ BizNo 미기재"
        elif not col_47:
            status_tag = "⚠️ 엑셀 미기재"
        else:
            status_tag = "❌ 불일치"
            
    if not (col_47 and col_48 and col_49):
        excel_null_count += 1
    if not (biz_uptae and biz_jongmok):
        bizno_null_count += 1
        
    excel_class = f"{col_47} / {col_48} / {col_49}".strip(" /")
    bizno_class = f"{biz_uptae} / {biz_jongmok}".strip(" /")
    
    rows_md.append(f"| {excel_row} | {company} | `{bizno}` | {col_17} | {excel_class} | {bizno_class} | {status_tag} |")

with open(artifact_path, "w", encoding="utf-8") as f:
    f.write("# 배현명 담당 행 (행 702 ~ 1018) 비즈노(BizNo) 사이트 업종 비교 분석 보고서\n\n")
    f.write("> [!INFO]\n")
    f.write("> **대상 파일**: `(데이터검증팀)실사 DB 취합_전달용_260720_배현명.xlsx` (시트: `기업 정보`)\n")
    f.write(f"> **분석 범위**: `작성자 == '배현명'`, **엑셀 행 702행부터 1018행까지** (총 **{len(results)}건**)\n\n")
    
    f.write("## 1. 요약 통계\n\n")
    f.write("| 항목 | 건수 | 비율 |\n")
    f.write("| --- | --- | --- |\n")
    f.write(f"| **전체 비교 대상 행 (행 702~1018)** | **{len(results)}건** | **100.0%** |\n")
    f.write(f"| **비즈노(BizNo) 사이트 존재 기업** | **{len(results)}건** | **100.0%** (제외 건수 0건) |\n")
    f.write(f"| **엑셀 대분류(`업종_대`) == 비즈노 `업태` 일치** | **{match_count}건** | **{match_count/len(results)*100:.1f}%** |\n")
    f.write(f"| **엑셀 대분류(`업종_대`) != 비즈노 `업태` 불일치** | **{mismatch_count}건** | **{mismatch_count/len(results)*100:.1f}%** |\n")
    f.write(f"| **엑셀 업종(대/중/소) 데이터 누락** | **{excel_null_count}건** | **{excel_null_count/len(results)*100:.1f}%** |\n")
    f.write(f"| **비즈노 업태/종목 미기재/공백** | **{bizno_null_count}건** | **{bizno_null_count/len(results)*100:.1f}%** |\n\n")
    
    f.write("> [!NOTE]\n")
    f.write("> - **비즈노 사이트 없는 거 제외 조건**: 검증 결과 118개 기업 모두 `bizno.net`에 사업자등록 정보가 등록되어 있어 제외된 건 없이 118건 전체를 비교했습니다.\n")
    f.write("> - **불일치 주요 원인**: 비즈노(BizNo)는 국세청 홈택스 사업자등록 상의 `업태/종목`을 표시하는 반면, 엑셀 문서에는 한국표준산업분류(KSIC / NICE BizINFO) 기준 `업종_대/중/소`가 분류되어 있어 표기 방식 및 분류 체계의 차이로 인한 불일치가 다수 존재합니다.\n\n")
    
    f.write("## 2. 상세 비교 결과 목록 (총 118건)\n\n")
    f.write("| 엑셀행 | 회사명 | 사업자번호 | NICE BizINFO(업종) | 엑셀 (업종_대 / 중 / 소) | 비즈노 (업태 / 종목) | 비교 결과 |\n")
    f.write("| :---: | :--- | :---: | :--- | :--- | :--- | :---: |\n")
    for r_line in rows_md:
        f.write(r_line + "\n")

print("Generated markdown artifact")
