import urllib.request
import urllib.parse
import re

# Test with business number from row 702: 와우미디어, 6051599850 (or 605-15-99850)
bizno = "6051599850"
url = f"https://bizno.net/article/{bizno}"

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

req = urllib.request.Request(url, headers=headers)

try:
    with urllib.request.urlopen(req) as resp:
        html = resp.read().decode('utf-8')
        print(f"Status 200 for {url}")
        # Extract title or content
        title = re.search(r'<title>(.*?)</title>', html, re.IGNORECASE)
        print("Title:", title.group(1) if title else "No title")
        
        # Save html sample
        with open(r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\sample_bizno.html", "w", encoding="utf-8") as f:
            f.write(html)
except Exception as e:
    print(f"Error fetching {url}: {e}")
