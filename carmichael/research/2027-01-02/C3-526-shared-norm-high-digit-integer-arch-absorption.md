# Smaller common modulus in the S² harmonic: high digit and exact integer archimedean absorption

January 2, 2027. Exact structural reduction of the independently checked E0² reciprocity chart. The resulting actual main phase is modulo E0, with genuinely smooth O(1) archimedean residual at the hard cap. No claim of cancellation, and no use of full E0² residue collisions to bound high-digit collisions.

## 1. High-digit split and exact integer phase absorption

For the notation in [C3-521](C3-521-shared-norm-E0-square-h-reciprocity-collision.md), put E=s²−q=b²+bc+c², S=s+a, w=E sbar modulo E². Assume the original coprime b,c and unit S modulo E. Neither n nor k is required to be a unit for this phase identity. The necessary S² h-residue harmonic, not sufficient for the full equation, was proved exactly equal to
  e_{E²}(n (E+k q²) inv(S−w)) e(n R),
  R=k s²[a s²−q(s+2a)]/(E² S²)−1/(E S).
For each actual a,b,c fix the unique representative
  z=z₀+E z₁ ∈ [0,E²), 0≤z₀,z₁<E,
  z=q² inv(S−w) mod E².
Then the exact harmonic is
  e_E(n[ Sbar+k z₁ ]) e(n k z₀/E²) e(n R).          (1)
The first inverse Sbar is modulo E. The low-digit factor is not identically one, but its phase is bounded uniformly by |n| K/E.

The real correction in (1) has a large integer part after scaling by E. Exactly,
  E R=k[a(s/S)²−q s²/(E S)]−1/S
      =k(a−b)+R_*,
  R_*=k[-a²(2s+a)/S²+a b/S+b³ s/(E S)]−1/S.         (2)
Proof: a[(s/S)²−1]=−a²(2s+a)/S², and b E=b³+s q gives
  b−q s²/(E S)=a b/S+b³ s/(E S).
Thus k(a−b) is an integer and can be absorbed into the MODULAR HIGH DIGIT, not omitted. With H(a;b,c)=z₁+a−b modulo E, the exact phase becomes
  e_E(n[ Sbar+k H(a;b,c) ]) e(n R_*/E) e(n k z₀/E²).  (3)
The true E and all high/low digits remain functions of the same actual physical b,c and vertex a. This is a common-modulus affine-k phase after exact archimedean absorption, rather than just linearizing a large real correction.

## 2. Smooth residual at the natural harmonic scale

Here A≤B≤C, S≈C, E≈C², k≈K=M/A, physical h-window H_h=AM/B, and N=C²/H_h. From (2),
  |R_*|≪ K (A²/C+AB/C+B³/C²)+C^{-1}.
The same bound holds for each fixed multi-index of normalized derivatives in a/A,b/B,c/C,k/K of the smooth rational expression R_* on the positive dyads. Indeed each numerator monomial has its own displayed scale; differentiating rational positive quadratic E or linear S after normalization costs O_j(1) relative to its magnitude. There is no reliance on cancellation inside a differentiated expression, and this statement is about the smooth rational factor, not the unit mask or the high/low digits.

At |n|≲N the smooth archimedean phase and each fixed normalized derivative satisfy
  |n| |R_*|/E ≪ (|n|/N) [ B/C+B²/(A C)+B⁴/(A² C²)+1/(H_h C) ].
Here NK/E≈K/H_h=B/A². At X=Z^{99} hard cap (A,B,C,K,N)=(Z13,Z15,Z17,Z5,Z18), the bracket is O(1): B/C=Z^{-2}, B²/(AC)=1, B⁴/(A² C²)=1. Thus the retained smooth modulation in (3) has uniformly bounded fixed-order derivatives at natural |n|/N=O(1), or subpower losses after standard Fourier truncation |n|≤N X^η. The n/N normalized derivatives satisfy the same statement. This contrasts with the unabsorbed real phase nR, whose cap size can be Z⁴.

## 3. Controlled Taylor expansion of the low digit (one or two labels)

A compact smooth nonnegative h-window W(h/H_h) in the necessary residue progression modulo S² has Poisson prefactor H_h/S²≈1/N and coefficient decay O_J((1+|n|/N)^{-J}). A fixed smooth translate or dyadic partition has the same decay with a smooth normalized coefficient. Any convention for the sign of the Fourier transform is valid if the corresponding signed n is used consistently.

Expand the low factor in (3):
  e(n k z₀/E²)=Σ_{j=0}^{d} (2π i n k/E)^j (z₀/E)^j / j!
                   + O_d((|n| K/E)^{d+1}).
This remainder is valid for all real arguments, by the integral Taylor formula with the modulus of the exponential equal to one. Weighted by the Poisson decay and summing n, the normalized error is O_d((N K/E)^{d+1}); its proof uses absolute convergence with J>d+2, not an unweighted number of truncated modes. The retained weights (z₀/E)^j depend on the true low digit and are bounded, but not asserted smooth in a or b,c.

For the sum of individual enlarged vertices over actual physical pairs, there are O(Q A K) pre-Poisson labels. At the cap this is Z50, N K/E=Z^{-11}; degree d=1 leaves global error O(X^ε Z28), below the X^{1/3}=Z33 target. More importantly for the DIRECT two-label target, the raw physical label count is O(Q A² K²)=Z68. In a product of two smooth h-residue windows, each expanded as above with d=3, expanding one factor at a time gives total error
  ≪ Q A² K² (N K/E)^4 ≪ X^ε Z24,
well below Z34. Indeed the normalized absolute Fourier mass of each exact factor and truncated polynomial is O(1) since NK/E≪1, and the individual Taylor error is O((NK/E)^4). Static label masks or positive necessary enlargements only decrease these absolute error bounds. This does NOT authorize arbitrary infinitely many derivative losses or dropping a harmonic amplitude in the main terms. It gives finitely many genuine high-digit signed sums at exactly the smaller modulus E and the retained smooth archimedean factor, with rigorously negligible remainder on these scales.

## 4. Exact low/high digit coupling (no spacing inference yet)

The digit z₀ is the least nonnegative root of S z₀≡q² modulo E. Define the signed integer j=(S z₀−q²)/E; it lies in an interval of length O(C) around −q²/E. Equivalently, if q²=E J₀+ρ with 0≤ρ<E, then j=t_a−J₀, t_a=(S z₀−ρ)/E with |t_a|≲C. The defining E² congruence gives exactly
  S z₁ ≡ sbar z₀−j mod E.
Consequently H=z₁+a−b mod E obeys the same true coupled formula. The variable j, z₀ and a are not independent. In particular the previously proved SAME-RESIDUE E² collision count (even after physical averaging) does not bound the high-digit affine phase differences in (3): equality of high digits can coexist with different low digits. Nor does fixing E provide an independent average over all E residues (the physical Eisenstein norm has divisor-many representations). The actual signed high-digit mean or a true near-collision/restriction estimate is still the missing step.

Independent mathematical AI cross-check passed all four sections, including the exact integer absorption, normalized derivative bounds, single and double-window Fourier error budgets, and coupled high digit. No short signed bound or external peer review is implied.