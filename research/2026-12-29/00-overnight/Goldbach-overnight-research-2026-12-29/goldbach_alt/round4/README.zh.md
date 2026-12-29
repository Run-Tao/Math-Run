# 第四轮成果：适应性截断的可证改进与本地预测器的精确边界

## 多尺度截断（固定 power 下限）

- 对任意有限数量的真实权 w_j（可含负号、随偶 X 变化、总变差≤log^D X）与 B_j∈[X^η,√X/log^K X]，两截断的点态自/互相关主项矩阵为秩一。若 t=Σ w_j，则 P*Λ=tG+o(X), P*P=t²G+o(X)，G=𝔖(X)X。这对有界增长的任意多 cutoff 一致。已知主项系数2t−t²≤1。
- 一旦保留 t=1 混合及自相关主项，全部非大真素数对的净尾部有符号贡献固定为−G+o(X)；单方向负正绝对质量至少 G+o(X)，所以仅缩负正质量的办法不能成功。
- 反射偶/奇（不是正/负）能量：P(p)=0 对大真素数的本地模型，普通 <P,Λ>=o(X)，故 L_o 能量=Λ_o 能量+P_o 能量+tG+o(X)。两个 Λ 能量都∼XlogX/2。固定 η 下 p>Bmax、q≤X^η 的完整不可移动半素数域进一步给 ||L_o||²≥[1/2+(−η−log(1−η))/2+o]XlogX（t=1）。
- 证明及正式适用边界：multiscale-rank-one-and-energy.zh.md。

## 两种可实际改善的 cutoff

- 硬固定幂 cutoff P_B 的 ordinary 方差≥Ω(Xlog²X)，由同点 gcd 正平方中 B/2<r≤B 一段证明。构造正权、总和1的平滑累计 F（真实离散权 w_j=F(j)−F(j+1)），等价两 Selberg log-truncation 权之线性组合，借 Goldston–Yıldırım 2003 Thm5.1 得 Θ(XlogX)，下降一个 log，仍保留秩一和上述限制。
- 慢 B=exp(κ(loglog X)^3) 则 P_B*P_B、P_B*Λ 同样保留任意固定 log 幂精度；||P_B||²≪X(loglog X)^15=o(XlogX)。完全 B-smooth、巨大 smooth part a>A₀=B^{C_A loglog X} 的尾反射都可做到 O_A(X/log^A X)，B-rough 合数权又严格零。剩下的是小 smooth part×rough cofactor 的 mixed 类型及真素数。不能把不同 B 的局部删减直接合并成全局下界。
- 证明：slow-cutoff.zh.md。第三轮的 smooth triple 局部预算由数值子代理另证。

## 跳出 P(p)=0 的本地预测器 Q（本轮最简洁的 alternative construction）

- 取 ℓ=loglog X,B=exp(logX/ℓ²),u=∏_{p≤B}(1−1/p)，Q=u^{-1}1_{rough}。由 Bonferroni、CRT 和 BV 直接得到 ordinary ||Q||²=<Q,Λ>=X/u+O_A，以及 reflected Q*Q=Q*Λ=G+O_A（均任意 log 幂误差）。
- 因此 Λ−Q 的反射奇与偶能量真下降约 X/(2u)∼e^γ XlogX/(2ℓ²)，而不是先前 P(p)=0 家族必增加奇能量。所有非 rough 合数尾都变成0，rough 合数负权恒定 −1/u；除稀疏例外后其负负、单向负正质量都∼G，正正仍是真 prime-prime。没有得出其逐点正性。
- CRT local valuation law 可作精确 tensor 谱。对 bits 的 λ_p=1 (p|X) 或−1/(p−1) (p∤X)，由实 Fourier 系数平方得各 θ；P_B 的系数恰复现旧 gcd h_X 的正负主项。bit 的最负谱幅≤1/2（偶 X）；不能把它误套到全部 valuation 函数。所有模型精确公式与真实区间的估计范围已分开。
- 普通 local-L² 精确投影是 all-rough 类的真实平均 prime 权，而 Q 近乎它。更强：对任意满足 |h(a)|≤log^D X τ(a)^k 的 small smooth part 本地函数 T(n)，真实 R=Λ−Q 对 T 在普通和反射内积均 O_A(X/log^A X)，通过 grouped Bonferroni/CRT/weighted BV 证明加权汇总；不要求各个 a 的 BV 误差单独均匀。因此 Q 在这个函数类里近乎同时最小化反射奇/偶能量，除此局部优化没有额外降低单一奇范数的空间。嵌套 Q_B1,Q_B2 的新增普通能量是 X(1/u₂−1/u₁)，目标反射自相关/交叉均无主项。
- 证明：local-spectrum-and-rough-projection.zh.md。

## 有限实验（数值不代替渐近）

- multiscale_experiment.py / multiscale-data.json：硬 / signed / zero-sum / smoothed / 慢 cutoff proxy 比较，包含分离 V/U、反射奇偶及真实符号质量恒等式。X=10^6,A=16,B=501，117225 个不可移动 semiprime 位点精确权检查通过。普通 P 能量/(XlogX) hard=1.1933，smoothed=.2170；L 奇能量 hard=1.0662，smoothed=.5826；但负正绝对质量/(𝔖X) hard=1.7805，smoothed=1.0176，仍主项量级。有限 signed/zero-sum 尚有 cutoff 收敛误差，原样披露。
- rough-spectrum-experiment.py / rough-spectrum-data.json：4个 X、5个素数32状态的 4096 次精确 Fraction tensor eigen identity 验证；实际有限 rough Q 与精确投影、嵌套 Q 能量测试。X=10^6,B=7 时 Q*Q/G≈1.03549，Q*Λ/G≈1.03465；反射奇能量从5,523,209降至4,247,712，Q rough 常数4.375，有限最优投影4.368372。B 太小，负正/负负比例仍未达到理论渐近1，不能将有限比值冒充全体奇异主项。
- 所有证明按“具体导出/已知工具/严格限制”标注，数学主链不声称已完整 Lean 形式化；精确有限谱已用有理数做独立验证。文献优先权未完全确认。

**真正仍缺**：对 pure prime-prime pointwise 的非局部信息。上述真实局部算术、可解 mixed 相关、反射谱及本地最优投影可将已知和未知拆得极清楚；所有已证正负质量/能量并不能单凭局部输入完成强哥德巴赫。定量 Goldbach 下界与至少一个表示也已明确区分。

