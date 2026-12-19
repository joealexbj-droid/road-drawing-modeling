#!/usr/bin/env python3
"""量对照表：CSV 列 name,geometry,ledger,unit,source
输出差值/差%，差>1% 提示、>10% 必归因标记。"""
import csv, sys

def main(path):
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    print(f"{'构件':<24}{'几何量':>12}{'台账量':>12}{'差%':>9}  标记")
    flagged = 0
    for r in rows:
        g, l = float(r["geometry"]), float(r["ledger"])
        pct = (g - l) / l * 100 if l else float("inf")
        mark = "必归因" if abs(pct) > 10 else ("提示" if abs(pct) > 1 else "闭合")
        flagged += mark != "闭合"
        print(f"{r['name']:<24}{g:>12.2f}{l:>12.2f}{pct:>8.2f}%  {mark}  {r.get('source','')}")
    print(f"共 {len(rows)} 项，需关注 {flagged} 项")
    return 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: quantity_compare.py <compare.csv>"); sys.exit(2)
    sys.exit(main(sys.argv[1]))
