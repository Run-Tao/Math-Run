# 2027-01-02 PR #11 / #12 / #13 审查汇总

**基线**：`Run-Tao/Math-Run` `main` @ `7944c68f421e2f72cce698b8b11d8d4e66c6ce9a`
**审查日期**：2027-01-02
**证据边界**：所有 `PASS`、`exit 0` 和 `33/33` 都是内部/有限检查结论，不是外部人类同行评审；$C_3(X)\ll_\varepsilon X^{1/3+\varepsilon}$ 仍然 OPEN。

## 一、三份独立报告与总体判定

| PR | 分支 / HEAD | 内容 | 总体判定 |
|---|---|---|---|
| #11 | `codex/c3-finite-transfer-176` @ `44010337` | Codex 20–26；$179/528=1/3+1/176$ 有限转移候选、mixed root gap、low-GCD 约化 | 算术可复现；**有条件合并为候选/研究笔记**，不可称为已证定理 |
| #12 | `codex/c3-local-archive-20270101` @ `4c970a69` | Gemini Waves 1–54、历史研究与审计归档 | 技术安全但**文档层请求修改后合并**；不能原样当作当前状态归档 |
| #13 | `antigravity/c3-round06-low-gcd-bilinear-st-quad` @ `64dfb8e8` | Antigravity Round 6 五套结果与 hostile referee 审计 | **建议作为 Round 6 草稿/档案合并**；修正若干范围/范围表述后；建议合并顺序 `#11 → #13` |

**没有发现可确认的致命数学错误，也没有发现 PR 把全局指数从 $178/525$ 或 $179/528$ 越界宣称到 $1/3$。** 但这三份 PR 的证据等级、依赖关系和文档标注需要严格按以下结论理解。

---

## 二、PR #11：$179/528$ 有限转移

### 已核实

- 实际运行了 PR #11 中全部 8 个 Python 文件（证书 + 7 个 check 脚本），全部 exit 0；7 份 `*-verification.txt` 的有效输出行与本机逐行一致。
- 精确结果复现：
  - 68 个 witness，8 个区域顶点数 `[8,5,10,11,8,5,10,11]`；
  - 峰值 $P=6203609845607873519/18299531250000000000$；
  - 余量 $z-P=208513767126481/18299531250000000000\approx1.13945\times10^{-5}$；
  - 最小新约束余量 $111/11000000$；
  - $178/525-179/528=1/30800$。
- 175→176 证书的实质变化确认为只改自由参数：$z$、$\theta=21/25$、$\rho=163813/250000$、$(3,2)$ 权 $t=18/25$、近区 $\delta=109/5000$；其余预算沿用 C3-136。
- 额外独立复算了 Note 24/26 的线性证书、Note 25 的 relaxed LCM 公式（9139 三元组）与相位互反恒等式（5125 样本），未发现算术错误。

### 必须注意的限制

1. **不是新分析定理**。证书 docstring 自称 “Zero new analytic theorems over C3-136”；$179/528$ 是复用 C3-136 解析输入的有限转移 proof candidate，不是无条件证明。仍剩 $1/176$ 端点差距。
2. **独立检查器不是完全独立的第二实现**。`check_176_transfer.py` 通过 `runpy` 复用证书的 `pick`，`baseline_bound` 基本复制证书预算公式；它独立验证顶点枚举和计数，但不能发现共享预算公式错误，也不验证凸性和解析对应。
3. **“exact maximum” 范围**：仅是对有限顶点、有限 witness 网格的精确有理最大值；凸性和解析输入未由脚本验证。
4. **没有 176 对应的 Lean witness 证书**（175 有 `C3Factorial175Certificate.lean`）。
5. 文档小问题：Note 22/23 引用了不存在的草稿 commit `b4fdc91a88`；handoff 说 “three Python scripts” 但实际有 8 个 Python 文件；Note 26 的 $L(G)$ 首次定义漏写 individual mask；最小余量与峰值来自不同顶点；Python 记录为 3.13.9，本机用 3.12.14 复跑仍一致。
6. **核心开放问题**：Note 26 式 (2) $L(G)\preceq X/Q^2$ 明确 OPEN；Note 24 只处理 $\gcd(a,b+c)\ge X^{1/39}$ 扇区；Note 25 的 HB $1/480$ 缺口仍在；Note 21–25 的解析证明待外部审查。

**建议**：在 PR 描述、handoff 和 Note 20 摘要中统一写明“finite-transfer proof candidate conditional on C3-136 analytic inputs”；补充真正独立的 176 检查器或降低“independent check”的表述；修正版本引用和定义歧义；然后可作为研究笔记合并。**不要把 $179/528$ 当已证定理。**

---

## 三、PR #12：Gemini Waves 1–54 与历史归档

### 已核实

- 47 个纯新增文件（+7810 行），全部在两个归档目录，无既有源码修改；12 个随 PR Python 脚本均 exit 0。
- Wave 26 对 Wave 25 Track 2 的 four-comb reduction 的撤回是真实且一致的：README、full cloud export、Wave 27 均有记录；原因为 radial scales 不同。
- 4 个 independent audit 输出和 `empirical_t35_diagnostics.py` 输出与保存的 `.out` 逐行一致。
- 未发现密钥、token、邮箱或 `C:\Users\` 路径；Gemini README 的 wave/line 索引全部正确。

### 主要问题（均为文档/归档层）

1. **状态口径被取代但未标注**：归档中的 R2 旧稿仍保留 `PROVED`/`PASS` 强表述；main 已有更晚的 Reviewed 版和 Dot 独立更正稿，将 Energy-Geom、Moments-Analytic 的若干断言降格或修正；归档 README 未说明这些旧稿 superseded，却引导读者先看内部 Phase 2 报告。
2. **6 个断链**（全在 `HANDOFF_ANTIGRAVITY_R2.md`）：例如 `test_c3_37_determinant_adversarial.py` 未复制到 archive 相对路径，两个 Lean 文件/构建日志缺失。
3. **本机绝对路径泄露**：`HANDOFF_SWARM_20270101.md` 第 4、90、93–94 行仍含 `<local-root>\...`、`<local-python>\python.exe` 等；PR 描述的“local paths removed”不适用于该文件的全部内容。
4. **数值表/脚本一处不一致**：`scan_t35_all_methods.out.txt:117` 与随附脚本当前输出有一行差异（公式已改，快照未更新）；其余 123 行一致。
5. **SHA 回执不可复现**：归档报告声称 `verify_moments_analytic.py` 的 SHA 为 `ec779926...`；main 现版为 `548590b4...`（rc=0）。更像是后来修过脚本但报告/SHA 未同步，不是伪造，但应标注。
6. **Inventory 不完整**：归档 README 漏列 6 个 `.out.txt` 和 Phase 1 审计；R4 的被审稿/verify/Lean 全部缺失；R3 只有 3 个 scratch 脚本没有报告。
7. **README 只提示 Wave 26**，未列 Wave 29/30 Route B 关闭、Wave 40 撤回/referee catch 等其他重要更正；full export 第 17 行有一处格式损坏。

**建议**：技术上作为纯归档安全，但建议先做 P1/P2 文档修复再合并：加 superseded 声明和 Reviewed/Dot corrections 链接；修 6 个断链；清理本机路径；补 Inventory；标注数值表/SHA 差异；补 corrections 清单。若只按原样合并，应在索引中明确“历史原文、未经认证、不代表当前状态”。

---

## 四、PR #13：Antigravity Round 6

### 已核实

- **27/27 个 PR 新增 Python 脚本 exit 0**；另有 5 个基线 Codex 脚本（来自 PR #11，不在 PR #13/main）也全部 exit 0 且与 `Baseline-Codex24-26-Check.md` 一致。
- **Lean**：根部用本机 Lean 4.19.0 实际编译 `TrackBIdentities.lean`，exit 0；6/6 定理通过；`wave54_factorization` 等 5 个依赖 `[propext, Quot.sound]`，`jensen_cube_floor` 只依赖 `[propext]`；无 sorry/axiom。回执在 `lean_trackB_out.txt`。
- 全局指数：handoff、Track A/B/C、Inspirer 都明确保留 $178/525$ 与 $179/528$，只声称受限扇区剪枝、共线闭包、精确恒等式和 barrier；**未发现全局 C3 指数越界**。
- Track B 的 $a_2=2$ 密度 $1/(2\pi^2)$ 与 $a_2=3$ Legendre twist $(2/m)$ 的修正真实生效，报告/脚本/审计一致；独立暴力复核支持这些权重。
- Track A 的 LP 对偶证书、Track C 的 $\alpha=1$ BQF 计数公式、Salié–Conic/Poisson/乘性/坏素数分类的已证部分、`M'_{b,c}` 的 Weil 证明均已逐段核对或数值复核；未发现循环或伪造。

### 已确认问题（非致命，但应修）

1. **`e=0` 的 “ALL / 7,152” 有限核验只枚举了 $m<q$**。扩到 $m<2q$ 后同一区间有 **37,080** 个有序三元组；真正双 dyadic 盒子有 **504** 个，其中 **300 个（$m\ge q$）被现有脚本和 hostile audit 漏掉**。例：$(b,c)=(11,67),q=737,a=(4,5,6),m=(458,716,888)$。**这不是 Thm 2.1 的反例**：解析证明只用 $M<Q$，且对全部 37,080 验证关键整除断言 0 失败；但 `test_e0_theorem.py:124` 的 “Verified ALL” 和 handoff/报告样本表述必须更正。
2. **“33/33” 的 5 个基线脚本不在 PR #13/main**，而来自 PR #11；PR #13 内独立可复跑是 27 Python + 1 Lean。handoff 的复现命令只列 7 个 Python + Lean，漏掉 20 个 probe 和基线脚本。建议合并顺序 `#11 → #13`。
3. **Track B Thm 2.2(2)** 的一般 $n=dr^2$ Gauss 和锁定只在证明中处理了 $n=1$；一般 $n$ 应降为 EMPIRICAL/CONJECTURE 或补证。
4. **Track B Thm 2.3 Layer 3** 的“分剩余类”路径暗用子矩阵范数 $(B/A)^{1/2}$，不能由全局 $\|M'\|_2\ll B^{1/2}$ oracle 推出；应标为 heuristic/需子矩阵 oracle。Dirichlet 特征路径仍成立。
5. **B1** 的 Jensen 窗口实际是 $r\in(32,33)$（$r=32$ 由单调性），不是整个 $(31.5,33)$；**B3** 的 $n=0$ 墙依赖 $A^2T^2$ 粗界，换成 $QT^2/A$ 后 max-G 通过、equilateral 打平；**B5** $p=2$ 时 rank 是 2 不是 3（定性障碍仍成立）；**Track C Thm 3.1** 应写 $D_1\ge AT$（Ridge 为 $D_1=AT$ 对数尺度），“complete bad-prime” 中部分子情形仅 FINITE-CHECK。
6. **过期标签/文档**：Inspirer 仍把 Track A P1–P3 标为 UNVERIFIED、small-$\alpha$ “closes cleanly” 与自身 CONDITIONAL 矛盾；handoff 的 manifest 路径少 `research/antigravity_r6/`；$I_0$ 小数 0.581523 应为 0.581496；Lean 回执未随 PR 提交；Windows CRLF 令 `sha256sum -c` 全报错（用 `git show` 的 LF blob 校验则 35/35 一致）。

**建议**：可以合并为 Round 6 研究档案/草稿；合并前或紧随补丁修正上述 P2 文档/范围项。若把它当作“已认证成果”而非研究草稿，应等待外部人类同行评审。**不要将 `PASS`/`33/33` 解读为外部认证结论。**

---

## 五、综合结论与合并顺序

1. **main 仍应保持 $178/525$ 作为最新内部候选；$179/528$ 只是 PR #11 的有限转移候选。** 两者都未经过外部人审，$1/3$ 仍 OPEN。
2. **PR #11 可以先合并为候选研究笔记**（修文档后）；其算术有限检查可靠，但必须保留“依赖 C3-136 解析输入”的声明。
3. **PR #12 作为历史归档应先修 P1/P2 文档再合并**，尤其要清理本机路径、标注 superseded、修断链和 Inventory。
4. **PR #13 作为 Round 6 研究档案可在 P2 修正后合并**，建议顺序 `#11 → #13`；它没有全局指数越界，但 `e=0` 有限核验的 $m<q$ 漏检和 33/33 跨 PR 依赖需要显式写明。
5. **本次审查没有确认任何材料推翻了 $178/525$ 或 $179/528$ 的候选证明链，但也没有把它们升级为已证定理。** 外部人工审稿仍是必要下一步。

### 输出文件

- PR #11 详细报告：`pr11.md`
- PR #12 详细报告：`pr12.md`
- PR #13 详细报告：`pr13.md`
- 根审查员复跑回执：`verify_track*_out.txt`、`probe_*_out.txt`、`audit_*_out.txt`、`lean_trackB_out.txt`
