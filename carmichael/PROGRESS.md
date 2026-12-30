# Carmichael $C_3(x)$ 研究进度

最后更新 2026-12-30 14:35（本地时间）。完成 Round 1 四代理协作：**给出初等无条件 $C_3(x) \ll_\varepsilon x^{8/23+\varepsilon}$（$\approx 0.347826 < 7/20 = 0.35$）候选新纪录**，经 `c3-referee` 独立复审与本机复跑零缺口通过，现移交 Dot 盲审与 Lean 4.19 形式化。

## 一句话状态
`PROVED`（待 Dot 独立盲审与 Lean 形式化）：$C_3(x) \ll x^{8/23}\exp(C\log x/\log\log x) \ll_\varepsilon x^{8/23+\varepsilon}$，无需 Heath-Brown 指数和界 3。已对齐 OEIS A087788 枚举全部 `3,284` 个 $n \le 10^{14}$ 的 3-Carmichael 数。

## 关键文件
先看 [HANDOFF_FOR_DOT.md](HANDOFF_FOR_DOT.md)（完整交接方案、6 个盲审检查点、死胡同清单与 `9/26` 攻关路线），主证明 [trackA_final_report.md](trackA_final_report.md)，审稿总账 [referee_verdict_8_23.md](referee_verdict_8_23.md) / [phase2_final_verdicts.md](phase2_final_verdicts.md)，Track B 与界 6 [trackB_final_report.md](trackB_final_report.md)，实证数据 [empirical/c3_1e14.csv](empirical/c3_1e14.csv)。

## 状态记录
- 2026-12-30 13:37 立项，建立 `README.md` 与 `hb_lp_verify.py`（复现 Heath-Brown 2007 `7/20` 瓶颈）。
- 2026-12-30 14:35 完成 Round 1：修正 `README.md` 界 2 符号笔误（`- ha` → `+ ah`）；`bound3-reciprocity` 证得 `8/23`，`c3-referee` 独立通过（含 935/935 素数幂对抗测试）；`bound12-divisors` 证得界 6（五行重证 `5/14`）、行列式法地板与 $\mathcal{E}_5$ 差 $A^{1/4}$ 诊断；`c3-empirical` 枚举至 $10^{14}$ 并定位 `k_{ij}=0` 尖峰；写出 [HANDOFF_FOR_DOT.md](HANDOFF_FOR_DOT.md) 交接 Dot。
