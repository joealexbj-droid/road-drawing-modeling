#!/usr/bin/env python3
"""桥涵落位变换：局部坐标 -> 线路坐标。
给定中心桩号处线路点 (x0,y0)、切线方位角、斜交角，
刚体变换局部点；高程不变。左右幅方向约定须先实读生成脚本核对。"""
import math, sys

def transform(points, origin, tangent_deg, skew_deg=90.0, mirror=False):
    """points: [(lx,ly)] 局部坐标（lx 沿桥轴、ly 横桥向）。
    skew_deg: 桥轴与线路切线交角，正交=90。mirror: 左右幅镜像修正。"""
    t = math.radians(tangent_deg)
    # 桥轴方向 = 切线方向旋转 (180-skew)；横桥向与之垂直
    a = t + math.radians(180 - skew_deg)
    ux, uy = math.cos(a), math.sin(a)
    vx, vy = -uy, ux
    out = []
    for lx, ly in points:
        if mirror:
            ly = -ly
        out.append((origin[0] + lx * ux + ly * vx,
                    origin[1] + lx * uy + ly * vy))
    return out

if __name__ == "__main__":
    if "--demo" in sys.argv:
        pts = [(0, 0), (20, 0), (20, 10), (0, 10)]  # 合成桥面四角
        for p in transform(pts, (1000.0, 2000.0), tangent_deg=30, skew_deg=75):
            print(f"{p[0]:.3f}, {p[1]:.3f}")
    else:
        print("usage: placement_transform.py --demo  # 或 import transform()")
