#!/usr/bin/env python3
"""清单对不上汇总：CSV 列 code,name,unit,boq_qty,drawing_qty,unit_price,category
drawing_qty 留空 = 图纸无可比量；category: normal/contract（合同口径单列）。
输出对上/对不上/无可比量/合同口径四类与金额影响排序。"""
import csv, sys

def main(path):
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    matched, mismatched, no_drawing, contract = [], [], [], []
    for r in rows:
        price = float(r.get("unit_price") or 0)
        boq = float(r["boq_qty"])
        if r.get("category") == "contract":
            contract.append((r, boq * price)); continue
        if not (r.get("drawing_qty") or "").strip():
            no_drawing.append((r, boq * price)); continue
        dq = float(r["drawing_qty"])
        diff_money = (dq - boq) * price
        pct = (dq - boq) / boq * 100 if boq else 0
        (matched if abs(pct) <= 1 else mismatched).append((r, diff_money, pct))
    print(f"对上 {len(matched)} 叶；对不上 {len(mismatched)} 叶，"
          f"差额合计 {sum(m for _, m, _ in mismatched):,.2f} 元")
    print(f"图纸无可比量 {len(no_drawing)} 叶，整叶敞口 {sum(m for _, m in no_drawing):,.2f} 元")
    print(f"合同口径单列 {len(contract)} 叶，{sum(m for _, m in contract):,.2f} 元")
    print("金额影响 Top（对不上+无可比量）：")
    top = sorted([(abs(m), r, m) for r, m, _ in mismatched] +
                 [(abs(m), r, m) for r, m in no_drawing], reverse=True)[:10]
    for _, r, m in top:
        print(f"  {r['code']} {r['name']}: {m:+,.2f} 元")
    return 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: boq_mismatch.py <boq.csv>"); sys.exit(2)
    sys.exit(main(sys.argv[1]))
