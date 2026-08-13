import zipfile
import xml.etree.ElementTree as ET
import re
import json

file_path = r"C:\Users\Administrator\Downloads\(데이터검증팀)실사 DB 취합_전달용_260720_배현명.xlsx"

z = zipfile.ZipFile(file_path)

# Load shared strings
shared_strings = []
if 'xl/sharedStrings.xml' in z.namelist():
    ss_xml = z.read('xl/sharedStrings.xml')
    root = ET.fromstring(ss_xml)
    ns = {'ns': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
    for si in root.findall('ns:si', ns):
        texts = [t.text for t in si.findall('.//ns:t', ns) if t.text]
        shared_strings.append(''.join(texts))

# Use iterparse for sheet1.xml to stop at row 1018
sheet_file = z.open('xl/worksheets/sheet1.xml')

def get_col_idx(cell_ref):
    match = re.match(r'([A-Z]+)(\d+)', cell_ref)
    if match:
        col_str, row_str = match.groups()
        num = 0
        for c in col_str:
            num = num * 26 + (ord(c) - ord('A') + 1)
        return num - 1, int(row_str)
    return 0, 0

ns_prefix = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'

rows_list = []

for event, elem in ET.iterparse(sheet_file, events=('end',)):
    if elem.tag == f'{ns_prefix}row':
        r_idx = int(elem.attrib['r'])
        if r_idx > 1018:
            break
            
        row_cells = {}
        for c in elem.findall(f'{ns_prefix}c'):
            cell_ref = c.attrib['r']
            c_idx, _ = get_col_idx(cell_ref)
            t = c.attrib.get('t')
            v_elem = c.find(f'{ns_prefix}v')
            val = None
            if v_elem is not None and v_elem.text is not None:
                v_text = v_elem.text
                if t == 's':
                    val = shared_strings[int(v_text)]
                else:
                    val = v_text
            row_cells[str(c_idx)] = val
        rows_list.append({'excel_row': r_idx, 'data': row_cells})
        elem.clear() # clear memory

cache_path = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch\excel_cache_1018.json"
with open(cache_path, "w", encoding="utf-8") as f:
    json.dump(rows_list, f, ensure_ascii=False, indent=2)

print(f"Successfully cached {len(rows_list)} rows (up to 1018) into {cache_path}")
