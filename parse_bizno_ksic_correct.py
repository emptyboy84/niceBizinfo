import urllib.request
from bs4 import BeautifulSoup
import json
import concurrent.futures
import time

res_path = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\bizno_fetch_results.json"
with open(res_path, "r", encoding="utf-8") as f:
    results = json.load(f)

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

def extract_bizno_ksic_clean(item):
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
            
            for tr in soup.find_all('tr'):
                th = tr.find(['th', 'td'])
                if th and ('표준산업분류' in th.get_text() or '산업분류' in th.get_text()):
                    td = tr.find('td')
                    if td:
                        has_ksic = True
                        p_tags = td.find_all('p')
                        if p_tags:
                            for p in p_tags:
                                txt = p.get_text(strip=True)
                                if txt.startswith('대분류'):
                                    dae = txt.split(':', 1)[-1].strip()
                                elif txt.startswith('중분류'):
                                    jung = txt.split(':', 1)[-1].strip()
                                elif txt.startswith('소분류'):
                                    so = txt.split(':', 1)[-1].strip()
                                elif txt.startswith('세분류'):
                                    se = txt.split(':', 1)[-1].strip()
                                elif txt.startswith('세세분류'):
                                    sese = txt.split(':', 1)[-1].strip()
                        else:
                            # Fallback if no <p> tags
                            full_txt = td.get_text(strip=True)
                            if '대분류' in full_txt:
                                # Simple parse
                                parts = full_txt.split('분류')
                                for pt in parts:
                                    if pt.startswith(' :'):
                                        pass
    except Exception as e:
        print(f"Error {bizno}: {e}")
        
    return {
        **item,
        'bizno_has_ksic': has_ksic and (dae is not None or jung is not None or so is not None),
        'bizno_대분류': dae,
        'bizno_중분류': jung,
        'bizno_소분류': so,
        'bizno_세분류': se,
        'bizno_세세분류': sese
    }

print("Parsing clean BizNo 표준산업분류 (대/중/소분류) for 118 companies...")
start_t = time.time()
with concurrent.futures.ThreadPoolExecutor(max_workers=15) as executor:
    clean_results = list(executor.map(extract_bizno_ksic_clean, results))

end_t = time.time()
print(f"Done in {end_t - start_t:.2f} seconds!")

out_path = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\bizno_ksic_clean_results.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(clean_results, f, ensure_ascii=False, indent=2)

print("Saved clean results!")
