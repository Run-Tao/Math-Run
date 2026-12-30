import Std

/-! Finite exponent arithmetic for the restricted T^35 pruning sectors.
These inequalities are integer-scaled logarithmic comparisons only.
They do not formalize the lattice counting, Fourier projection, CRT,
root-count, or binary quadratic form lemmas. -/
namespace C3WingPruning

structure Wing (a b c m T rho : Int) : Prop where
  ha_lo : 4*T-rho ≤ a
  ha_hi : a ≤ 4*T+rho
  hb_lo : 5*T-rho ≤ b
  hb_hi : b ≤ 5*T+rho
  hc_lo : 5*T-rho ≤ c
  hc_hi : c ≤ 5*T+rho
  hm_lo : 7*T-rho ≤ m
  hm_hi : m ≤ 7*T+rho
  hrho : 0 ≤ rho

/-- Common dual gcd tail: three numerator exponents before division by G. -/
theorem dual_gcd_numerators (a b c m T rho : Int) (h : Wing a b c m T rho) :
    3*a ≤ 12*T+4*rho ∧
    2*c+m-b ≤ 12*T+4*rho ∧
    m+c ≤ 12*T+4*rho := by
  rcases h with ⟨ha0,ha1,hb0,hb1,hc0,hc1,hm0,hm1,hr⟩
  omega

/-- Common dual gcd tail: terms not divided by G. -/
theorem dual_gcd_remainders (a b c m T rho : Int) (h : Wing a b c m T rho) :
    a+m ≤ 11*T+7*rho ∧
    2*c+2*m-2*a-b ≤ 11*T+7*rho := by
  rcases h with ⟨ha0,ha1,hb0,hb1,hc0,hc1,hm0,hm1,hr⟩
  omega

/-- A positive local gcd cutoff beats the boundary when rho is small enough. -/
theorem dual_gcd_strict (a b c m T rho delta : Int)
    (h : Wing a b c m T rho) (hd : 4*rho < delta) (ht : 7*rho < T) :
    3*a-delta < 12*T ∧
    2*c+m-b-delta < 12*T ∧
    m+c-delta < 12*T ∧
    a+m < 12*T ∧
    2*c+2*m-2*a-b < 12*T := by
  have h1 := dual_gcd_numerators a b c m T rho h
  have h2 := dual_gcd_remainders a b c m T rho h
  omega

/-- Enlarged low-cell covolume and cubic-tail numerators. -/
theorem cubic_tail_numerators (a b c m T rho : Int) (h : Wing a b c m T rho) :
    2*c-3*a+m-b ≤ 7*rho ∧
    2*c+m-b ≤ 12*T+11*rho ∧
    -3*a+4*c+2*m-2*b ≤ 12*T+11*rho := by
  rcases h with ⟨ha0,ha1,hb0,hb1,hc0,hc1,hm0,hm1,hr⟩
  omega

/-- A cutoff exp(log_T L) with ell > 7 rho has a strict cubic-tail saving. -/
theorem cubic_tail_strict (a b c m T rho ell : Int)
    (h : Wing a b c m T rho) (he : 7*rho < ell) :
    2*c-3*a+m-b < ell ∧
    2*c+m-b-2*ell < 12*T ∧
    -3*a+4*c+2*m-2*b-2*ell < 12*T := by
  have h1 := cubic_tail_numerators a b c m T rho h
  have hr := h.hrho
  omega

/-- Both doubled enhanced-Gram cost branches are at most
    15*T+3*r+8*rho, where r is the reduced first coefficient exponent. -/
theorem gram_sector_upper (a b c m T rho r : Int) (h : Wing a b c m T rho) :
    2*m+3*r+c-a ≤ 15*T+3*r+8*rho ∧
    m+3*r+3*c+b-3*a ≤ 15*T+3*r+8*rho := by
  rcases h with ⟨ha0,ha1,hb0,hb1,hc0,hc1,hm0,hm1,hr⟩
  omega

/-- For r ≤ 3*T-delta with 8*rho < 3*delta, both doubled costs
    are strictly below 24*T. The large-r complement is not handled. -/
theorem gram_sector_strict (a b c m T rho r delta : Int)
    (h : Wing a b c m T rho) (hr : r ≤ 3*T-delta) (hd : 8*rho < 3*delta) :
    2*m+3*r+c-a < 24*T ∧ m+3*r+3*c+b-3*a < 24*T := by
  have h1 := gram_sector_upper a b c m T rho r h
  omega

end C3WingPruning
