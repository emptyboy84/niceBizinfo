import zipfile
import xml.etree.ElementTree as ET
import re

file_path = r"C:\Users\Administrator\Downloads\(데이터검증팀)실사 DB 취합_전달용_260720_배현명.xlsx"

z = zipfile.ZipFile(file_path)

# Load shared strings
shared_strings = []
if 'xl/sharedStrings.xml' in z.namelist():
    ss_xml = z.read('xl/sharedStrings.xml')
    root = ET.fromstring(ss_xml)
    # NS
    ns = {'ns': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
    for si in root.findall('ns:si', ns):
        # text inside t or r/t
        texts = [t.text for t in si.findall('.//ns:t', ns) if t.text]
        shared_strings.append(''.join(texts))

print(f"Loaded {len(shared_strings)} shared strings")

# Read sheet1.xml
sheet_xml = z.read('xl/worksheets/sheet1.xml')
root = ET.fromstring(sheet_xml)
ns = {'ns': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}

def get_col_idx(cell_ref):
    match = re.match(r'([A-Z]+)(\d+)', cell_ref)
    if match:
        col_str, row_str = match.groups()
        num = 0
        for c in col_str:
            num = num * 26 + (ord(c) - ord('A') + 1)
        return num - 1, int(row_str)
    return 0, 0

rows_data = {}
for r in root.findall('.//ns:row', ns):
    r_idx = int(r.attrib['r'])
    row_cells = {}
    for c in r.findall('ns:c', ns):
        cell_ref = c.attrib['r']
        c_idx, _ = get_col_idx(cell_ref)
        t = c.attrib.get('t')
        v_elem = c.find('ns:v', ns)
        val = None
        if v_elem is not None and v_elem.text is not None:
            v_text = v_elem.text
            if t == 's':
                val = shared_strings[int(v_text)]
            else:
                val = v_text
        row_cells[c_idx] = val
    rows_data[r_idx] = row_cells

print(f"Total rows parsed: {len(rows_data)}")

# Header (Row 1)
headers = rows_data.get(1, {})
print("Headers count:", len(headers))
for c_idx in sorted(headers.keys()):
    if c_idx < 10 or c_idx in [17, 47, 48, 49]:
        print(f"Col {c_idx}: {headers[c_idx]}")

# Inspect rows where Col 0 (A) is "배현명"
bae_rows = []
for r_idx in sorted(rows_data.keys()):
    r = rows_data[r_idx]
    author = r.get(0)
    if author == "배현명":
        bae_rows.append((r_idx, r))

print(f"Total '배현명' rows: {len(bae_rows)}")

out_path = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\fast_bae_result.txt"
with open(out_path, "w", encoding="utf-8") as f:
    f.write(f"Total rows in sheet: {len(rows_data)}\n")
    f.write(f"Total '배현명' rows: {len(bae_rows)}\n\n")
    for r_idx, r in bae_rows:
        f.write(f"Row {r_idx}: 작성자={r.get(0)}, 회사명={r.get(2)}, 사업자번호={r.get(3)}, 홈페이지={r.get(9)}, Col17(NICE={r.get(17)}), Col47(대)={r.get(47)}, Col48(중)={r.get(48)}, Col49(소)={r.get(49)}\n")

print("Done XML parsing!")
