import urllib.request
from bs4 import BeautifulSoup
import json
import re

res_path = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\bizno_fetch_results.json"
with open(res_path, "r", encoding="utf-8") as f:
    results = json.load(f)

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

# Test 5 companies
for item in results[:5]:
    bizno = item['bizno']
    url = f"https://bizno.net/article/{bizno}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req) as resp:
            html = resp.read().decode('utf-8')
            soup = BeautifulSoup(html, 'html.parser')
            
            print(f"\n=================== Company: {item['company']} ({bizno}) ===================")
            
            # Print all th and td texts
            for tr in soup.find_all('tr'):
                print(tr.get_text(separator=' | ', strip=True))
                
            # Search for any text with 분류 or 업종
            print("--- Matches for 분류 / 업종 / 코드 / 표준 ---")
            for elem in soup.find_all(text=re.compile(r'분류|업종|코드|표준')):
                txt = elem.parent.get_text(strip=True)
                if len(txt) < 100:
                    print("  *", txt)
    except Exception as e:
        print(f"Error {bizno}: {e}")
