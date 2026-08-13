import json
import sys

# Reconfigure stdout to UTF-8
sys.stdout.reconfigure(encoding='utf-8')

with open(r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\bizno_ksic_clean_results.json", "r", encoding="utf-8") as f:
    results = json.load(f)

print("=" * 80)
print("1. [비즈노 표준산업분류(대/중/소) vs 엑셀 업종(대/중/소) 비교 결과]")
print("=" * 80)

ksic_mismatches = []
for r in results:
    if not r.get('bizno_has_ksic'):
        continue
    ex_dae = str(r.get('col_47') or '').strip()
    ex_jung = str(r.get('col_48') or '').strip()
    ex_so = str(r.get('col_49') or '').strip()
    
    biz_dae = str(r.get('bizno_대분류') or '').strip()
    biz_jung = str(r.get('bizno_중분류') or '').strip()
    biz_so = str(r.get('bizno_소분류') or '').strip()
    
    if ex_dae != biz_dae or ex_jung != biz_jung or ex_so != biz_so:
        ksic_mismatches.append((r['excel_row'], r['company'], r['bizno'], f"{ex_dae}/{ex_jung}/{ex_so}", f"{biz_dae}/{biz_jung}/{biz_so}"))

if not ksic_mismatches:
    print("✅ 불일치 0건! (비즈노에 표준산업분류가 존재하는 104개 기업 모두 엑셀 대/중/소와 100% 일치합니다)")
else:
    for m in ksic_mismatches:
        print(f"엑셀행 {m[0]} | {m[1]} ({m[2]})\n  - 엑셀  : {m[3]}\n  - 비즈노: {m[4]}")

print("\n" + "=" * 80)
print("2. [비즈노 홈택스 신고 업태 vs 엑셀 업종_대 불일치 목록 (참고)]")
print("=" * 80)

uptae_mismatches = []
for r in results:
    ex_dae = str(r.get('col_47') or '').strip()
    biz_uptae = str(r.get('bizno_uptae') or '').strip()
    if ex_dae and biz_uptae and ex_dae != biz_uptae:
        uptae_mismatches.append((r['excel_row'], r['company'], r['bizno'], ex_dae, biz_uptae))

print(f"총 {len(uptae_mismatches)}건 불일치 (홈택스 신고 업태와 표준산업분류 대분류 차이):\n")
for idx, m in enumerate(uptae_mismatches, start=1):
    print(f"[{idx:02d}] 엑셀행 {m[0]:4d} | {m[1]} (사업자번호: {m[2]})\n     - 엑셀 업종_대: '{m[3]}'\n     - 비즈노 업태  : '{m[4]}'")

print("=" * 80)
