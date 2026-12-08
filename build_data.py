# ใช้: python build_data.py IQ09-MT.xlsx  -> สร้าง data.json (โหลดไวบนมือถือ)
import sys, json, pandas as pd
df = pd.read_excel(sys.argv[1] if len(sys.argv) > 1 else 'IQ09-MT.xlsx', dtype=str).iloc[:, :11].fillna('')
mats, nm, locs = {}, {}, {}
def ix(d, k): return d.setdefault(k, len(d))
rows = [[r[5], ix(mats, (r[0], r[1])), ix(locs, r[4]), r[3], r[6], ix(nm, r[7]), r[8], r[9][:10], r[10]] for r in df.itertuples(index=False)]
json.dump({'mat': list(mats), 'loc': list(locs), 'nm': list(nm), 'rows': rows}, open('data.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(rows), 'rows')
