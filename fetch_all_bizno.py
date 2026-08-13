import json
import urllib.request
from bs4 import BeautifulSoup
import concurrent.futures
import time

cache_path = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\excel_cache_1018.json"
with open(cache_path, "r", encoding="utf-8") as f:
    rows = json.load(f)

bae_rows = []
for item in rows:
    r_idx = item['excel_row']
    d = item['data']
    if d.get('0') == '배현명':
        bizno_raw = str(d.get('3', '')).replace('-', '').strip()
        if len(bizno_raw) > 10:
            bizno_raw = bizno_raw[:10]
        bae_rows.append({
            'excel_row': r_idx,
            'company': d.get('2'),
            'bizno': bizno_raw,
            'col_17': d.get('17'), # NICE BizINFO 업종
            'col_47': d.get('47'), # 업종_대
            'col_48': d.get('48'), # 업종_중
            'col_49': d.get('49')  # 업종_소
        })

print(f"Total 배현명 rows: {len(bae_rows)}")

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

def fetch_bizno(item):
    excel_row = item['excel_row']
    company = item['company']
    bizno = item['bizno']
    
    if not bizno or len(bizno) < 10 or not bizno.isdigit():
        return {**item, 'bizno_exists': False, 'reason': 'Invalid business number'}
        
    url = f"https://bizno.net/article/{bizno}"
    req = urllib.request.Request(url, headers=headers)
    
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            html = resp.read().decode('utf-8')
            soup = BeautifulSoup(html, 'html.parser')
            
            title = soup.title.string if soup.title else ""
            
            # Check if page is empty / not found
            if "등록된 정보가 없거나" in html or "조회 결과가 없습니다" in html or "bizno.net" in title and len(title.strip()) < 10:
                return {**item, 'bizno_exists': False, 'reason': 'Not found on BizNo'}
            
            # Parse table fields
            uptae = None
            jongmok = None
            page_company = None
            
            for tr in soup.find_all('tr'):
                th = tr.find(['th', 'td'])
                tds = tr.find_all('td')
                if th and tds:
                    key = th.get_text(strip=True)
                    val = " ".join([td.get_text(strip=True) for td in tds])
                    if "업태" in key or "업 태" in key:
                        uptae = val
                    elif "종목" in key or "종 목" in key:
                        jongmok = val
                    elif "회사명" in key:
                        page_company = val
            
            # Also check if page company name exists or table exists
            if not page_company and not uptae and not jongmok and ("사업자등록번호" not in html and "국세청" not in html):
                return {**item, 'bizno_exists': False, 'reason': 'No table data'}
                
            return {
                **item,
                'bizno_exists': True,
                'bizno_company': page_company,
                'bizno_uptae': uptae,
                'bizno_jongmok': jongmok,
                'bizno_url': url
            }
    except Exception as e:
        return {**item, 'bizno_exists': False, 'reason': str(e)}

# Fetch in parallel with 10 threads
print("Fetching 118 companies from BizNo site...")
start_t = time.time()
results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
    results = list(executor.map(fetch_bizno, bae_rows))

end_t = time.time()
print(f"Finished fetching in {end_t - start_t:.2f} seconds!")

exists_count = sum(1 for r in results if r['bizno_exists'])
not_exists_count = len(results) - exists_count

print(f"BizNo site exists: {exists_count}")
print(f"BizNo site missing/not found: {not_exists_count}")

res_path = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\bizno_fetch_results.json"
with open(res_path, "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print(f"Saved results to {res_path}")
