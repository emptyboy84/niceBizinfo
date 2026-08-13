import urllib.request
from bs4 import BeautifulSoup

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

# Test with 6178211451 (Row 703) and 6178260307 (Row 704)
for bizno in ["6178211451", "6178260307", "2088603250"]:
    url = f"https://bizno.net/article/{bizno}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req) as resp:
        html = resp.read().decode('utf-8', errors='ignore')
        soup = BeautifulSoup(html, 'html.parser')
        
        for tr in soup.find_all('tr'):
            th = tr.find(['th', 'td'])
            if th and ('표준산업분류' in th.get_text() or '산업분류' in th.get_text()):
                print(f"=== {bizno} ===")
                td = tr.find('td')
                print("Raw TD HTML:", td)
                print("Raw text inside TD:", repr(td.get_text()))
                
                # Try splitting by spans or text nodes
                for child in td.children:
                    print("  Child:", repr(child.get_text(strip=True) if hasattr(child, 'get_text') else str(child).strip()))
