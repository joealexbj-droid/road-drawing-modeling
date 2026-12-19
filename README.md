# road-drawing-modeling

道路/桥涵工程图纸 → 工程量提取 → 真三维建模 → 清单核对 → 查看器交付
的 agent 技能包。精度优先、证据先行、无据不猜、差异单列。

An agent skill for road & bridge construction drawings: intake verification,
quantity extraction, true-3D IFC modeling, bill-of-quantities reconciliation,
difference classification, clarification drafting, and viewer/model-package
delivery. Accuracy first, evidence before claims, never guess a quantity,
always list differences instead of smoothing them over.

## 适用 / When to use

- 拿到道路、桥梁、涵洞施工图（PDF/DWG），要摸清真实工程量
- 建真三维模型并与台账量、清单量逐项对照
- 核对清单数量与图纸是否对上，列出对不上清单
- 组织设计/清单澄清函，交付可点选查量的查看器或 Windows 模型包

## 结构 / Layout

```
SKILL.md          技能主文件：红线、七阶段工作流、验收口径
references/       规则闸门、差异定性、澄清组织
scripts/          通用脚本（IFC核查/量对照/落位变换/清单汇总）
templates/        登记表、核对表、待核清单、报告模板
examples/         合成示例数据（非真实项目）
```

## 快速冒烟 / Smoke test

```bash
python3 scripts/quantity_compare.py examples/quantity_compare.csv
python3 scripts/boq_mismatch.py examples/boq.csv
python3 scripts/placement_transform.py --demo
python3 scripts/ifc_check.py examples/synth.ifc   # 无 IfcOpenShell 时降级为 STEP 实体计数
```

## 原则 / Principles

图纸本机处理、原件不改、无据标待核不猜、图签定名、
确定性计算不用 LLM 算量、差异单列、回溯修正回源头。

## License

MIT
