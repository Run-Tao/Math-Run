# C3-249 — A low-gcd, high-pair-lcm, medium-rank-two relaxed m-only family

This is an explicit obstruction to deriving a subpower common-neighbor count solely from the rank-two thin strip, low mutual gcds, high pair lcm, and distinct rational resonance labels. It does not retain the genuine relation \(q=b(s-b)\), and it does not impose the additional full \(k\)-integrality. In fact the chosen \(q\)'s lie outside the real factor-pair range. It is not a counterexample to actual LT3, any full-Korselt estimate, or any aggregate until additional work.

## 1. Prescribed labels

Let \(u\) grow through odd integers in a fixed arithmetic progression avoiding \(u=-1\bmod3\) and \(u=-2\bmod19\); for example \(u=1\bmod114\) works. Put
\[
v=u+2,\quad z=10u+1,\quad B=u^2,\quad
a_1=u(u+v),\quad a_2=v(u+v),\quad a_3=2uv,\quad s=uz.
\]
Then \((u,v)=1\), and \(z\) is coprime to \(2uv(u+v)\): any common prime with \(v\) divides 19, any with \(u+1\) divides 9, and \((z,u)=1\), \(z\) odd. The \(a_i\)'s are distinct (their ordering can be permuted), in a common doubling interval for large \(u\), and each \(a_i,s\asymp B\), with every \(a_i<s/2\). The six mutual gcds of the four labels are \(O(u)=O(B^{1/2})\): explicitly
\[
(a_1,a_2)=u+v,\quad(a_1,a_3)=2u,\quad(a_2,a_3)=2v,\qquad
(a_1,s)=(a_3,s)=u,\quad(a_2,s)=1.
\]
Thus both low-gcd conditions \(<B^{2/3}\) from the balanced hard box hold at a fixed power margin. The common lcm and each of the three pair-lcm's including \(s\) equal
\[
L=u v(u+v)z\asymp B^2,
\]
since each pair of \(a_i\)'s has lcm \(uv(u+v)\). This is greater than the low-lcm cutoff of scale \(B^{5/3}\), and below the medium strip upper scale \(B^{7/3}\).

Write \(c_i=L/a_i+L/s\). Then
\[
c_1=v z+v(u+v),\quad c_2=u z+v(u+v),\quad
c_3=(c_1+c_2)/2.
\]
In particular \(c_1,c_2\asymp B\), \(c_2/c_1\to1\), both are odd, and \(c_1-c_2=2z\). Since \((c_1,z)=1\), one has \((c_1,c_2)=1\). All lie in the rank-two rational plane \(x_1+x_2=2x_3\), of primitive normal \((1,1,-2)\).

## 2. Many nonparallel strip cells with positive errors

Set \(\epsilon_0=B^{-2/3}\). Because the residues \(c_2 j\bmod c_1\) form a permutation, there are \(\gg \epsilon_0 c_1\asymp B^{1/3}\) integers \(1\le j\le(c_1-1)/2\) with
\[
\|c_2 j/c_1\|\le \epsilon_0/200.
\]
Indeed in the full residue system there are \(\asymp \epsilon_0 c_1\) residues in that symmetric arc, and nonzero \(j\) pair with \(c_1-j\), exactly half in the given range. For each such \(j\), let \(k\) be the unique nearest integer to \(c_2j/c_1\), and define the integer vector
\[
Z=(2j,2k,j+k),\qquad \theta_0=2j/c_1.
\]
Then \(Z\) has rank-two plane relation \(Z_1+Z_2=2Z_3\), and \(|\theta_0 c_2-Z_2|\le \epsilon_0/100\), \(\theta_0 c_1=Z_1\). Each interval
\[
I_j=\theta_0+[2\epsilon_0,2.1\epsilon_0]/c_1
\]
lies in \((0,1)\), for large \(B\), and all such intervals are disjoint because their centers have spacing at least \(2/c_1\) and their widths are \(0.1\epsilon_0/c_1\). Uniformly on each of them, all three errors satisfy
\[
1.9\epsilon_0<\theta c_i-Z_i<2.2\epsilon_0.
\]
This follows from \(c_2/c_1\to1\), the initial error bound, and the average relation for the third coordinate.

None of the three ratios \(Z_i/c_i\) are equal to another: an equality of any two would imply all three equal, by the average relation; and equality of the first two with \((c_1,c_2)=1\) forces \(c_1\mid Z_1\), contrary to \(0<Z_1<c_1\). Thus these cells are genuinely nonparallel, and they do not belong to a pairwise-equal rational resonance class.

Each interval \(L I_j\) contains \(\asymp L\epsilon_0/c_1\asymp B^{1/3}\) integers \(t\). Moreover unit integers modulo \(L\) in each such interval number \(\gg_\eta B^{1/3-\eta}\), for every fixed \(\eta>0\): the exact elementary inclusion-exclusion interval count is its length times \(\varphi(L)/L\), up to error \(O(\tau(L))\), and both losses are subpower for these polynomial heights. Taking the harmless divisor exponent small enough yields the bound uniformly. Summing disjoint cells yields at least \(\gg_\eta B^{2/3-\eta}\) distinct units \(t\) in \((0,L)\).

## 3. Relaxed common neighbors, with actual short positive m digits but no real factor pair

For each retained \(t\), choose the unique integer \(q\in[2L,3L)\) with \(q t=1\bmod L\). Then \(q\) is a unit modulo \(a_1 a_2 a_3 s\), since their prime divisors all divide \(L\). Distinct \(t\)'s give distinct \(q\)'s. Put
\[
n=(qt-1)/L,\qquad m_i=n c_i-q Z_i.
\]
These are exact integers and
\[
m_i=q((t/L)c_i-Z_i)-c_i/L,\qquad
m_i\equiv-\overline{a_i}-\overline{s}\pmod q.
\]
The congruence uses \(Ln\equiv-1\bmod q\) and \(c_i=L/a_i+L/s\). The three \(m_i\) are positive, satisfy \(m_i\asymp B^{4/3}\), and all simultaneously belong to one dyadic-width interval (for example \([3.5L\epsilon_0,7L\epsilon_0]\) for sufficiently large \(u\)) by \(q\in[2L,3L)\) and the positive error bounds. They are shorter than the \(q\) modulus by a fixed power. Even the auxiliary m-only \(h_i=((a_i m_i+1)s+a_i)/q=t(a_i+s)-a_i s Z_i\) are genuine positive integers.

The rational resonance values \(D_i=m_i/(1/a_i+1/s)=L m_i/c_i\) are pairwise distinct in each fiber, since \(m_i/c_i=n-q Z_i/c_i\) and the ratios \(Z_i/c_i\) were pairwise distinct. Thus selecting a representative of each rational class does not reduce these three labels.

For each fixed prescribed triple \(a_i\) and prescribed \(s\), there are consequently \(\gg_\eta B^{2/3-\eta}\) relaxed products \(q\) with all three m-only neighbors, low gcds, high pair-lcm, nonparallel rank-two strip, and distinct \(D_i\). However \(L/s^2=v(u+v)/(uz)\to1/5\), so each \(q\ge2L>s^2/4\) for large \(B\). No such label can come from positive real \(b,c\) with \(b+c=s,bc=q\), let alone actual integer coprime factor pairs. The additional \(a_i\mid m_i+h_i\) conditions are not imposed.

In particular, using rank-two strip occupancy plus those gcd and distinct-resonance conditions alone, without the real and integral factor-pair shape, cannot prove a uniform subpower codegree. This example says nothing against the actual sampled triple moment or the extra full-\(k\) pair problem. The generic interaction between the inverse residue and the true factor-pair sample remains essential.

## 4. The same obstruction inside the real factor-pair range

One can retain real positive factor-pair feasibility and still separate the construction from actual integer pairs. Replace \(z=10u+1\) by \(z=100u+1\), and choose odd \(u\) with \(u=0\bmod3\), \(u=1\bmod11\), \(u=1\bmod199\). Such a fixed arithmetic progression exists by CRT. All gcd arguments are unchanged: the possible common primes of \(z\) with \(v\) divide 199; those with \(u+1\) divide 99. Both sets are avoided by these choices. In the unit \(t\) selection, additionally require \(t=1\bmod3\). Since \(3\mid L\), the interval unit count on this progression still has density \((1/3)\prod_{p\mid L,p\ne3}(1-1/p)\) up to \(O(\tau(L))\), by inclusion-exclusion, and so retains the same count up to subpower loss.

Now \(L/s^2\to1/50\), and every \(q\in[2L,3L)\) satisfies \(0<q<s^2/4\) for large \(u\). Its two distinct real roots with sum \(s\) and product \(q\) are positive, comparable to \(B\) with fixed constants, and the smaller exceeds all \(a_i\): indeed that smaller root is greater than \(q/s\ge2v(u+v)\sim4B\), whereas \(a_i\sim2B\). Nevertheless \(q t=1\bmod L\) and \(t=1\bmod3\) force \(q=1\bmod3\); as \(s=0\bmod3\),
\[
s^2-4q=2\bmod3
\]
is never an integer square. Thus all these labels satisfy the real factor-pair inequalities, order and scales, but definitively no integer factor pair. The same full count, thin-strip geometry, distinct rational resonance classes and m-only integrality hold unchanged. This variant emphasizes that the genuine integer-square condition, not merely real shape, is essential. Neither variant imposes full \(k\)-integrality or refutes an aggregate bound.

**Internal review:** all four sections independently passed arithmetic audit and coordinating review. No human peer review. The normal in this example has zero sum, so the collinear-triple fiber deletion also explains why this fixed-codegree example does not obstruct the actual aggregate method.
