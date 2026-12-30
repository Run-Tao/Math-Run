# GoldBach 项目进度

最后更新 2026-12-30 11:54（北京时间）。Codex 第 7 轮用 Hecke 乘积大筛和六次矩压缩到真五素数，225 格双标记下界稿为主项的 .9924。

## 一句话状态

第 7 轮待独审，双标记源只剩五素数区域需提高。尚未证明强哥猜。

## 目录地图

- [research/codex/round07](research/codex/round07) 谱乘积、六次矩、长变量与公开研究台结果对照。

- [research/codex/round06](research/codex/round06) 含移动余数的层平均、相位修补、双标记主稿和有限验证。

- [research/codex/round05](research/codex/round05) 包含三重光滑区间、短系数合并与后段筛的复算。

- [research/codex/round04](research/codex/round04) 保存第四轮的单侧截断、解析余项、失败版本复算和验证。

- [NEXT.md](NEXT.md) 保留 Dot 的交接索引。它早于主分支最近的 F24、A49 和 C27 程序。
- [research/codex/round01](research/codex/round01) 保存第一轮角模型推导、证书和回执。
- [research/codex/round02](research/codex/round02) 保存第二轮筛法、倒数能量估计和测试。
- [research/codex/round03](research/codex/round03) 保存第三轮双向计数、指定标记及其验证。
- [reviews/codex](reviews/codex) 保存独立审稿。

## 关键文件

[第 7 轮](research/codex/round07/README.md) · [两个谱估计](research/codex/round07/moments.md) · [光滑长块](research/codex/round07/long.md) · [外部结果边界](research/codex/round07/public.md)

[第六轮主稿](research/codex/round06/README.md) · [谱估计](research/codex/round06/spectral.md) · [分散](research/codex/round06/transfer.md) · [回执](research/codex/round06/run-receipt.json)

[第五轮主稿](research/codex/round05/README.md) · [证书](research/codex/round05/certificate.json) · [回执](research/codex/round05/run-receipt.json)

[第四轮主稿](research/codex/round04/README.md) · [粗糙源分解](research/codex/round04/source.md) · [回执](research/codex/round04/run-receipt.json)

[第三轮主稿](research/codex/round03/README.md) · [任意标记子集与例外界](research/codex/round03/marks.md) · [整数证书](research/codex/round03/certificate.json) · [实际回执](research/codex/round03/run-receipt.json)

[第二轮证明稿](research/codex/round02/README.md) · [模数分组](research/codex/round02/dispersion.md) · [平均四次矩](research/codex/round02/energy.md) · [实际回执](research/codex/round02/run-receipt.json)

[研究报告](research/codex/round01/README.md) · [PR #5 审稿](reviews/codex/pr5.md) · [精确计算](research/codex/round01/verify.py) · [几何引理](research/codex/round01/PacketGeometry.lean) · [数值证书](research/codex/round01/certificate.json) · [运行回执](research/codex/round01/run-receipt.json)

## 已完成

- 07 · 修正负筛权的点态不等式，覆盖四块、六块以上和合数细分。第七轮 10 项 Lean 及两套 Python 均实跑。

第 6 轮得到 17 个总指数至少 0.5244 的标记格。在 P6 下，四个近等长素因子可计，六块及以上均可覆盖。近极限零素数模型需要有号差超过 0.00000851。

第 5 轮把粗糙卷积扩展到六项并验证三块的短因子可合并。0.27793 为正，0.27795 的同一证书为负。

第四轮重算正反两个方向的全部积分，加入四块删除成本。13 条 Lean 引理通过，有限卷积核对到 60000，复现第一版失败数值。

第三轮的 10 组交换下界和 0.179 标记已通过独立浮点复算。Lean 验证 9 条有限代数，实际整数样本验证了交换和标记计数。分析部分依赖上轮起点及早段，无需中段。

第二轮加入反向 Buchstab 扣除与中段换组，得到角上界 3.439358 及门槛 0.2715 的正余量。有限参数和测试已跑，解析证明待审。

基准 `b9abef6d`，审查对象 [PR #5](https://github.com/Run-Tao/GoldBach/pull/5) 的 `a99ae927`。复跑原稿 Python 和 Lean、主分支 F24 和 C27。本轮给出两个矩条件的等价刻画、临界值区间和选区修补。原稿与主线索引未改。

## 下一步

- 07 · 对五个素因子中最小三项和 < .5828 的部分证明 (3)，或使 (2) 的损失小于 .000004。

先独查第六轮 S2、S3 及 (8) 的相位分离，再处理剩余四、五块。此前 2–5 轮引用的引理 4.6 需联读本轮 transfer.md 的第 1、5 节。

独立核对命题 5.4 的权、尺度和切格。总指数超过 0.5244 的双标记下界仍遇到四个近等长因子。

优先检查第四轮 (5) 的首达分解、指定边互素条件、主特征还原的先后次序，再研究能单独分离素数的同权估计。

复核第三轮的任意子集权是否全放在无 Siegel–Walfisz 要求的边上。研究在单素数一侧下，如何获得对相同余项奇偶性的约束。

优先复核第二轮 D2 中段分组、三变量 E3、可变下筛截点及小素数拼接。寻找区分一、二因子质量的同权有号信息。

1. 独立复核引理 A 的符号、定理 B 的投影密度和引理 C 的换元。未经交叉审稿不计入已证主线。
2. 复查 F24 在 C27 第一组标记上的完整解析转移。若转移通过，可据审稿第 3 节排除 PR #5 的具体 3A 和 3B 模型。
3. 考察引入九因子来源后同号论证能否保留。针对推论 D，真实素数仍缺逐偶数的单侧估计。

## 已知陷阱

- 第七轮 T 已除以 B₀。单列五块后不能直接乘下筛，须保留 (4) 的修正。

- 反射余数和尺度同阶，互反余相不能直接丢弃。μ 模型的双标记缺额只给必要条件。即使排除该类也未证明猜想。

- 绝对值估计只给对数节省。三个小除数必须并在同一系数内。切勿从单侧上界的四块删除推出下界。

- 四块项只能在乘非负点态权前删去。旧版起点直接替换后段给负余量，不能复用浮点差分中算大的旧成本。

- 第三轮的标记例外界需要对任意标记子集都有效。仅有全局相对误差不够。两个符号在混合来源上同时存在也不能直接缩到单素数来源。

- 反向下筛须筛到真实标记（严格不含标记自身）。对单个余数成立的定理也必须核查是否允许该余数随 N 变化。
- 两素因子允许余项的正下界不能单独推出素数对。Lean 不覆盖无穷极限中的解析估计。

- 原 C26 双标记与定理 2 的改动支撑不相交。联合指数超出已知水平不保证观测值发生变化。
- 临界值只针对前三类非负来源且满足半立方三阶矩相等的模型。它不是实际素数的分布指数。Lean 只验证有限代数与齐次几何。
- 本机另有同名的早期笔记目录，不能覆盖。当前 Git 根目录为 `D:\Run_Tao\repos\GoldBach`。
- Windows 对照原稿输出须将 CRLF 统一为 LF。不要使用 Python 的 `-O`。

## 验证命令

从本仓库根目录执行，使用 Python 3、Node.js 与 Lean 4.19.0。Lean 可直接用本机保留的便携版，其他环境使用对应的 `lean` 命令。

~~~powershell
$lean = '.git/lean-4.19.0-windows/bin/lean.exe'
if (!(Test-Path -LiteralPath $lean)) { $lean = 'lean' }
python -I -B research/codex/round07/certify.py
python -I -B research/codex/round07/check.py
& $lean research/codex/round07/FiveCore.lean
python -I -B research/codex/round06/certify.py
python -I -B research/codex/round06/check.py
& $lean research/codex/round06/HeckeWindow.lean
python -I -B research/codex/round05/certify.py
python -I -B research/codex/round05/check.py
& $lean research/codex/round05/ThreeBlocks.lean
python -I -B research/codex/round04/certify.py
python -I -B research/codex/round04/check.py
& $lean research/codex/round04/RoughLog.lean
python -I -B research/codex/round03/certify.py
python -I -B research/codex/round03/check.py
& $lean research/codex/round03/Exchange.lean
python -I -B research/codex/round02/certify.py
python -I -B research/codex/round02/check.py
& $lean research/codex/round02/Packing.lean
python -I -B research/codex/round01/verify.py
& $lean research/codex/round01/PacketGeometry.lean
python -I -B research/2026-12-29/C-independent-geometry/verify-c27-three-marker-d20-and-cap-repair.py
node research/2026-12-29/F-independent-audit/verify-f24-asymmetric-triple-dispersion.mjs
~~~

如需重播 PR #5，先从独立工作树取得固定提交。已存在时直接使用。

~~~powershell
$sha = 'a99ae927099685e6da56c3ea29df6209c7723114'
if (!(Test-Path -LiteralPath '.git/pr5-review')) {
  git fetch --no-tags origin $sha
  git -c core.autocrlf=false worktree add --detach .git/pr5-review $sha
}
$pr = '.git/pr5-review/research/2026-12-29/10-antigravity-physical-caps-and-cubic-resolution'
& $lean "$pr/Round10PhysicalCapsAndCubic.lean"
python -I -B "$pr/certify_round10.py"
~~~

## 状态记录

- 2026-12-29 23:05 · Codex 第 1 轮，分支 `codex/round01-packet-audit`。新增[审稿](reviews/codex/pr5.md)、[研究及验证](research/codex/round01/README.md)。主线及其他代理原稿保持原状。
- 2026-12-29 23:36 · Codex 第 2 轮，分支 `codex/round02-moving-sieve`。新增[带标记双向筛](research/codex/round02/README.md)、[解析余项](research/codex/round02/dispersion.md)、[平均能量](research/codex/round02/energy.md)与[验证](research/codex/round02/run-receipt.json)。仍待独立审稿。
- 2026-12-30 08:21 · Codex 第 3 轮，分支 `codex/round03-reflected-signs`。新增[指定层和奇偶性](research/codex/round03/README.md)、[按标记计的例外](research/codex/round03/marks.md)及[验证](research/codex/round03/run-receipt.json)。未改动主线及其他人原稿。
- 2026-12-30 08:38 · Codex 第 4 轮，分支 `codex/round04-rough-log`。加入粗糙整数的卷积对数、分组和早段筛的修正，候选门槛 0.27535 待独立复核。[研究报告](research/codex/round04/README.md) · [实际回执](research/codex/round04/run-receipt.json)。
- 2026-12-30 08:52 · Codex 第 5 轮，分支 `codex/round05-three-blocks`。用 Maynard 命题 5.4 处理三块，近似分解候选门槛 0.27793，未经独立审查。[研究报告](research/codex/round05/README.md) · [实际回执](research/codex/round05/run-receipt.json)。
- 2026-12-30 11:22 · Codex 第 6 轮，分支 `codex/round06-hecke-average`。提出层平均和保留相位的分散估计，把双标记素数源归约为四、五块有号差。[研究报告](research/codex/round06/README.md) · [实际回执](research/codex/round06/run-receipt.json)。
- 2026-12-30 11:54 · Codex 第 7 轮，分支 `codex/round07-five-core`。用 Hecke 乘积大筛和六次矩压缩到真五素数，225 格双标记下界稿为主项的 .9924。[研究报告](research/codex/round07/README.md) · [实际回执](research/codex/round07/run-receipt.json)。
