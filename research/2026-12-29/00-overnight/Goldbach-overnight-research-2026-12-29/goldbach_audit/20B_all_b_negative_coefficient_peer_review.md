# 20B. 完整临界负漏反定理去除 b 质量限制（独立核验）
2026-12-29。root 发现可用 Kπ 的**真实相位符号**而不是粗绝对值界；已独立核验通过。对审稿19和20A 的主定理，原条件 ∫b≤11/10 不再需要，所有原允许的 b（实偶、0≤b≤1、支[-1,1]、内平顶1）均适用。只在完整原形 raw critical 窗口，不改变原非临界归约。

令 B=∫_{-1}^1 b(z)dz≤2。正 chirp 的精确 Fresnel 式为
\[
K_\pi(0)=\frac{1}{\sqrt2\,\pi}\int_{-1}^1
      b(z)\exp(i[\pi/4-z^2/(2\pi)])\,dz .
\]
因为 |z|≤1, π>3 ⇒π/4−1/(2π)>0，故角度在 [0,π/4]，cos≥cos(π/4)=1/√2。由于 b≥0（不能删），
\[
\operatorname{Re}K_\pi(0)\ge B/(2\pi).
\]
W₀ 紧支于(−2π,2π)、赤道 cardinal 与实偶确保 W₀(π)=W₀(−π)=1/2，W₀(0)=1。仍令 L 周期化 Fresnel 泄漏、L_e 筛偶 Fourier index。L(0)=0，L(π)=1−ReKπ，故
\[
L_e(0)=(1-\operatorname{Re}K_\pi)/2
\le1/2-B/(4\pi).
\]
对于 π/2 的任意实轴代表 |θ|≥π/2，Fresnel 粗界 |Kθ|≤B/π，W₀ cardinal 非负权和1，得 L_e(π/2)=ReL(π/2)≥1−B/π。相减：
\[
L_e(\pi/2)-L_e(0)\ge1/2-3B/(4\pi)\ge1/2-3/(2\pi)>0.
\]
这里最后严格性只需π>3。由绝对 Fourier 收敛，−2∑_{j≡2 mod4}ℓ_j>0，必有固定非零偶负系数 j₀。完整19 primorial amplification、真实 AP mean 与对数模数 SW proof、20A 条件幂次模数 GRH proof 随即原样成立。任何固定 c∈(0,1] 亦可同理：Kθ,c 的 prefactor 乘 c，θ=π 的 cosine 角为π/4−c²z²/(2π)仍属[0,π/4]，所以 gap≥.5−3cB/(4π)>0；使用已审16 α=0 及 fixed c 的真实 transfer 常数。主稿若只写 c=1，不需扩大表述。

因此最终定理的核心 b 类真正是所有原允许 plateau，不再是限制质量的示例。Gevrey log-setback 正面结果与此更广 raw critical countertheorem 仍不冲突。新旧 proofs 的区别只是以 exact Fresnel 的 real part 提升负系数证据；无需修改算术放大或数论假设。仍不宣称已证明 Goldbach、实际 Goldbach 例外或发表优先权。

