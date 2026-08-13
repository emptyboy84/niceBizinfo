import urllib.request
from bs4 import BeautifulSoup
import json
import concurrent.futures
import re
import time

res_path = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\bizno_fetch_results.json"
with open(res_path, "r", encoding="utf-8") as f:
    results = json.load(f)

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

def extract_bizno_ksic(item):
    excel_row = item['excel_row']
    company = item['company']
    bizno = item['bizno']
    
    url = f"https://bizno.net/article/{bizno}"
    req = urllib.request.Request(url, headers=headers)
    
    dae, jung, so, se, sese = None, None, None, None, None
    has_ksic = False
    
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            html = resp.read().decode('utf-8', errors='ignore')
            soup = BeautifulSoup(html, 'html.parser')
            
            # Find tr with 표준산업분류
            for tr in soup.find_all('tr'):
                th = tr.find(['th', 'td'])
                if th and ('표준산업분류' in th.get_text() or '산업분류' in th.get_text()):
                    tds = tr.find_all('td')
                    full_txt = " | ".join([t.get_text(strip=True) for t in tds])
                    has_ksic = True
                    
                    # Parse 대분류, 중분류, 소분류
                    # Pattern: 대분류 : XXX | 중분류 : YYY | 소분류 : ZZZ
                    m_dae = re.search(r'대분류\s*:\s*([^|]+)', full_txt)
                    m_jung = re.search(r'중분류\s*:\s*([^|]+)', full_txt)
                    m_so = re.search(r'소분류\s*:\s*([^|]+)', full_txt)
                    m_se = re.search(r'세분류\s*:\s*([^|]+)', full_txt)
                    m_sese = re.search(r'세세분류\s*:\s*([^|]+)', full_txt)
                    
                    if m_dae: dae = m_dae.group(1).strip()
                    if m_jung: jung = m_jung.group(1).strip()
                    if m_so: so = m_so.group(1).strip()
                    if m_se: se = m_se.group(1).strip()
                    if m_sese: sese = m_sese.group(1).strip()
                    break
    except Exception as e:
        print(f"Error {bizno}: {e}")
        
    return {
        **item,
        'bizno_has_ksic': has_ksic,
        'bizno_대분류': dae,
        'bizno_중분류': jung,
        'bizno_소분류': so,
        'bizno_세분류': se,
        'bizno_세세분류': sese
    }

print("Parsing BizNo 표준산업분류 (대/중/소분류) for 118 companies...")
start_t = time.time()
with concurrent.futures.ThreadPoolExecutor(max_workers=15) as executor:
    ksic_results = list(executor.map(extract_bizno_ksic, results))

end_t = time.time()
print(f"Done in {end_t - start_t:.2f} seconds!")

out_path = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\bizno_ksic_results.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(ksic_results, f, ensure_ascii=False, indent=2)

print("Saved to bizno_ksic_results.json")
