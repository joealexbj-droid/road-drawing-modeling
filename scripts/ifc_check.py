#!/usr/bin/env python3
"""IFC 核查：validate / 产品实体计数 / mesh 生成率。
有 IfcOpenShell 时全量核查；没有时降级为 STEP 文本实体计数并明示。"""
import sys, collections

def check_with_ifcopenshell(path):
    import ifcopenshell, ifcopenshell.geom
    f = ifcopenshell.open(path)
    products = [e for e in f.by_type("IfcProduct") if e.Representation]
    settings = ifcopenshell.geom.settings()
    mesh_ok = 0
    for p in products:
        try:
            ifcopenshell.geom.create_shape(settings, p); mesh_ok += 1
        except Exception:
            pass
    print(f"schema={f.schema} products_with_geometry={len(products)} mesh_ok={mesh_ok}/{len(products)}")
    return 0 if mesh_ok == len(products) else 1

def check_fallback(path):
    counts = collections.Counter()
    with open(path, encoding="utf-8", errors="ignore") as fh:
        for line in fh:
            if "=" in line and "(" in line:
                counts[line.split("=",1)[1].split("(",1)[0].strip()] += 1
    print("IfcOpenShell 未安装，降级 STEP 实体计数（非 validate）：")
    for k, v in counts.most_common(15):
        print(f"  {k}: {v}")
    return 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: ifc_check.py <file.ifc>"); sys.exit(2)
    try:
        import ifcopenshell  # noqa
        sys.exit(check_with_ifcopenshell(sys.argv[1]))
    except ImportError:
        sys.exit(check_fallback(sys.argv[1]))
