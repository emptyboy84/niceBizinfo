from bs4 import BeautifulSoup
import re

with open(r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\sample_bizno.html", "r", encoding="utf-8") as f:
    html = f.read()

soup = BeautifulSoup(html, 'html.parser')

print("Page Title:", soup.title.string if soup.title else None)

# Print table rows or key value pairs
table_data = {}
for tr in soup.find_all('tr'):
    th = tr.find(['th', 'td'])
    tds = tr.find_all('td')
    if th and tds:
        key = th.get_text(strip=True)
        val = " | ".join([td.get_text(strip=True) for td in tds])
        table_data[key] = val

out_path = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\bizno_parsed.txt"
with open(out_path, "w", encoding="utf-8") as f:
    f.write(f"Parsed table data for 6051599850:\n\n")
    for k, v in table_data.items():
        f.write(f"{k} : {v}\n")
        
    f.write("\n\nAll text snippets containing 업종:\n")
    for elem in soup.find_all(text=re.compile(r'업종')):
        f.write(f"- {elem.parent.get_text(strip=True)}\n")

print("Done parsing bizno sample")
