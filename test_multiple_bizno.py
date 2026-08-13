import urllib.request
from bs4 import BeautifulSoup
import pandas as pd
import time
import re

file_path = r"C:\Users\Administrator\Downloads\(데이터검증팀)실사 DB 취합_전달용_260720_배현명.xlsx"
df = pd.read_excel(file_path, sheet_name='기업 정보')

# Filter 배현명 rows up to excel row 1018 (index <= 1016)
df_bae = df[(df.iloc[:, 0] == '배현명') & (df.index + 2 <= 1018)]

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

results = []

for idx, row in df_bae.head(10).iterrows():
    excel_row = idx + 2
    company = row.iloc[2]
    bizno_raw = str(row.iloc[3]).replace('-', '').strip()
    # Format business number if needed (10 digits)
    if len(bizno_raw) > 10:
        bizno_raw = bizno_raw[:10]
    
    url = f"https://bizno.net/article/{bizno_raw}"
    
    col_dae = row['업종_대']
    col_jung = row['업종_중']
    col_so = row['업종_소']
    col_17 = row.iloc[17] # NICE BizINFO 업종
    
    status_code = None
    bizno_uptae = None
    bizno_jongmok = None
    bizno_exists = False
    
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=5) as resp:
            status_code = resp.status
            html = resp.read().decode('utf-8')
            soup = BeautifulSoup(html, 'html.parser')
            
            # Check if page indicates not found / no result
            # E.g. title or content "정보가 없습니다" or empty
            page_text = soup.get_text()
            if "등록된 정보가 없거나" in page_text or "조회 결과가 없습니다" in page_text:
                bizno_exists = False
            else:
                bizno_exists = True
                for tr in soup.find_all('tr'):
                    th = tr.find(['th', 'td'])
                    tds = tr.find_all('td')
                    if th and tds:
                        key = th.get_text(strip=True)
                        val = " ".join([td.get_text(strip=True) for td in tds])
                        if "업태" in key or "업 태" in key:
                            bizno_uptae = val
                        elif "종목" in key or "종 목" in key:
                            bizno_jongmok = val
    except Exception as e:
        status_code = str(e)
        bizno_exists = False
        
    results.append({
        'excel_row': excel_row,
        'company': company,
        'bizno': bizno_raw,
        'bizno_exists': bizno_exists,
        'excel_대': col_dae,
        'excel_중': col_jung,
        'excel_소': col_so,
        'excel_17': col_17,
        'bizno_업태': bizno_uptae,
        'bizno_종목': bizno_jongmok
    })
    time.sleep(0.2)

df_res = pd.DataFrame(results)
out_path = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\sample_comparison.txt"
with open(out_path, "w", encoding="utf-8") as f:
    f.write(df_res.to_string())

print("Done sample comparison")
