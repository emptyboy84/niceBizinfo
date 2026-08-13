import json

with open(r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\bizno_ksic_results.json", "r", encoding="utf-8") as f:
    results = json.load(f)

for item in results[:10]:
    print(f"Row {item['excel_row']} | {item['company']}")
    print(f"  Excel : ex_dae={repr(item.get('col_47'))}, ex_jung={repr(item.get('col_48'))}, ex_so={repr(item.get('col_49'))}")
    print(f"  BizNo : biz_dae={repr(item.get('bizno_대분류'))}, biz_jung={repr(item.get('bizno_중분류'))}, biz_so={repr(item.get('bizno_소분류'))}")
    print("-" * 60)
