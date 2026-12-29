# 强哥德巴赫独立研究夜间交付

**请先打开 root_reports/Goldbach-night-report-zh.md，再按路线进入证明正文。** 核心正反端点结果另有 24 页更新版可阅读英文工作稿 manuscript/Curved-Farey-windows-working-note.pdf（同目录 TeX 源码）。 尚未证明强哥德巴赫猜想。本包包含独立推导、审稿、数值和有限形式化证据，不主张未经文献核对的优先权。

## 最推荐的阅读顺序
1. 主报告 §1.5：粗数预测器 Q；goldbach_alt/round4/local-spectrum-and-rough-projection.zh.md、goldbach_audit/12_rough_projection_spectrum_peer_review.md。
2. 主报告 §2：原 Gamma 相位的真实高径均方限制与临界端点；goldbach_unconditional/endpoint-major-arc-leakage.md、logarithmic-farey-endpoint.md，完整窗负尾无界和定量加强：goldbach_unconditional/full-window-critical-negative-tail.md，goldbach_overnight/full-critical-negative-leakage.md；独立审稿16、18、19、20A/B/C、21、22A/B；逆曲率修复 goldbach_phase/round7/exact-warped-critical-mask.md，有限严格证书 goldbach_alt/round6；去偏与零位置逆定理 goldbach_phase/round8/raw-critical-debias.md；可选宽度常数与双侧分类 goldbach_unconditional/critical-constants-sign-classification.md；另有 goldbach_phase/round4/high-radial-minor-mean-square.md。
3. 主报告 §3 最后一节：真实奇滞后与非负锥点态证书；goldbach_phase/round5/odd-power-cone-and-rough-rr.md、goldbach_audit/14_odd_power_cone_RR_peer_review.md。
4. 无条件截断尾理论：goldbach_alt/round3/asymmetric-tail.zh.md、goldbach_overnight/subpower-smooth-elimination.md、mixed-core-class-sieve.md、goldbach_audit/10–11 系列。
5. 近期文献与发表价值：goldbach_audit/15_publication_value_and_prior_art.zh.md；Li–Liu Hardy 中心谱压缩 goldbach_phase/round6/li-liu-hardy-compression.md。
6. 原公式审稿：goldbach_audit/01_formula_by_formula_cn.md；原附件保存在 input/Goldbach-zero-phase-kit.zip，保持不变。

## 证据等级
- Markdown 推导及交叉审稿：每项的准确假设、误差、窗口和文献先例在正文。RH/GRH 条件定理与无条件定理分开。
- 数值实验：真实素数的有限 FFT 网格与直接/区间校验、真实 ζ 有限高度数据、人工模型反例分开。FFT 全网格从未声称严格证明无穷范围或严格极值。
- Lean：主证书八轮共 113 条实际编译成功，前86条含完整原始日志；第七轮7条恢复后已经实际复编、哈希一致；第八轮20条实际通过后云环境重置，末27条均保有明确标注的源码和实际运行回执恢复记录，不是原始日志。第八轮恢复副本尚未重编。其他辅助 Lean 文件单独计数。第九轮 critical-tail 7 条新有限代数定理已真实复编并保存原始日志，累计120条；见 goldbach_lean/round9-critical-tail。没有整体解析数论形式化，没有 Goldbach 定理。

## 复现
1. 在解压目录下运行以下纯 Python 精确有限检查：
   - python goldbach_overnight/check-mixed-classes.py
   - python goldbach_overnight/check-local-spectrum.py
   - python goldbach_unconditional/check-homometric-minor.py
   - python goldbach_unconditional/check-moments-midpoints.py
   - python goldbach_unconditional/check-radial-envelope.py
   运行前可复制整个目录，避免覆盖附带的 JSON/CSV 证书。
2. 其他数值程序的依赖和运行步骤见对应 README；主要使用 Python、NumPy/SciPy、mpmath、python-flint (Arb)。真素数与区间有限检测在 goldbach_numeric/doubletail 和后续 cone 附录中；real-zero 数据在 goldbach_numeric。
3. Lean 版本和 mathlib 依赖固定于各轮 lakefile / lean-toolchain / README；可按说明运行，不含体积很大的工具链缓存。附带的编译日志是实际检查的证明，恢复日志另标。
4. 部分代理脚本最初在云电脑共享目录运行；若脚本使用绝对路径，需将输入路径改为当前解压目录的相应文件。不要把目录路径问题解释成数值证明失败。
5. 校验包内文件：Linux 下 sha256sum -c CHECKPOINT-SHA256SUMS.txt；Windows 可用 PowerShell Get-FileHash 对照清单。清单不自包含其自身哈希。

完整定理及定量条件以各 proof 和 audit 文档为准。有限证书和模拟不替代全体偶数的证明。
