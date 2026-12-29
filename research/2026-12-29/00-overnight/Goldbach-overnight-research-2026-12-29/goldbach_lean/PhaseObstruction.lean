import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# Exact structural certificates for the real, same-sign leading phase

No assumption about zeta zeros occurs in these statements. The additive
constant -π/4 has been suppressed; N enters only through L = log N.
Neither this file nor its consequences prove an oscillatory sum estimate.
-/
namespace GoldbachPhase

open Real Set

noncomputable def phase (L x y : ℝ) : ℝ :=
  (x+y)*L + x*log (x/(x+y)) + y*log (y/(x+y))

noncomputable def kl (r q : ℝ) : ℝ :=
  r*(log r-log q) + (1-r)*(log (1-r)-log (1-q))

/-- The difference from the linear phase at angular centre q is exactly a
mass times the relative entropy of two Bernoulli laws. -/
theorem exact_gap (L S r q : ℝ) (hS : 0 < S) (_hr : 0 < r) (_hr' : r < 1)
    (_hq : 0 < q) (_hq' : q < 1) :
    phase L (S*r) (S*(1-r)) -
       (S*r*(L+log q) + S*(1-r)*(L+log (1-q))) = S*kl r q := by
  have hs : S*r+S*(1-r) = S := by ring
  simp only [phase,hs]
  have h₁ : S*r/S = r  := by field_simp [hS.ne']
  have h₂ : S*(1-r)/S = 1-r  := by field_simp [hS.ne']
  rw [h₁,h₂]
  unfold kl
  ring

private noncomputable def defect (r q : ℝ) := kl r q - 2*(q-r)^2

private noncomputable def slope (r q : ℝ) := (q-r)*(2*q-1)^2/(q*(1-q))

private theorem d_defect (r q : ℝ) (hq : 0 < q) (hQ : q < 1) :
    HasDerivAt (defect r) (slope r q) q := by
  have h0 : 1-q ≠ 0 := by linarith
  have hi : HasDerivAt (fun t : ℝ => t) 1 q := hasDerivAt_id q
  have hcomp : HasDerivAt (fun t : ℝ => 1-t) (-1) q := by
    simpa using ((hasDerivAt_const q (1 : ℝ)).sub hi)
  have h1 := ((hasDerivAt_const q (log r)).sub (Real.hasDerivAt_log hq.ne')).const_mul r
  have h2 := ((hasDerivAt_const q (log (1-r))).sub (hcomp.log h0)).const_mul (1-r)
  have h3 := (((hi.sub_const r).pow 2).const_mul (2 : ℝ))
  convert (h1.add h2).sub h3 using 1;
    first | rfl | (unfold slope; field_simp [hq.ne',h0]; ring)

/-- Binary Pinsker, with natural logarithms and interior parameters. Its
constant 2 gives a uniform lower bound for the discarded angular phase. -/
theorem binary_pinsker (r q : ℝ) (hr : 0 < r) (hR : r < 1)
    (hq : 0 < q) (hQ : q < 1) : 2*(q-r)^2 ≤ kl r q := by
  have base : defect r r = 0 := by simp [defect,kl]
  rcases le_total r q with h | h
  · have hd (t : ℝ) (ht : t ∈ Icc r q) :=
      d_defect r t (lt_of_lt_of_le hr ht.1) (lt_of_le_of_lt ht.2 hQ)
    have hm : MonotoneOn (defect r) (Icc r q) := by
      apply monotoneOn_of_hasDerivWithinAt_nonneg (f' := slope r) (convex_Icc r q)
      · exact fun t ht => (hd t ht).continuousAt.continuousWithinAt
      · exact fun t ht => (hd t (interior_subset ht)).hasDerivWithinAt
      · intro t ht
        have hmem : t ∈ Icc r q := interior_subset ht
        exact div_nonneg (mul_nonneg (sub_nonneg.mpr hmem.1) (sq_nonneg _))
          (mul_nonneg (hr.le.trans hmem.1) (by linarith [hmem.2]))
    have hc := hm (left_mem_Icc.mpr h) (right_mem_Icc.mpr h) h
    rw [base] at hc
    exact sub_nonneg.mp hc
  · have hd (t : ℝ) (ht : t ∈ Icc q r) :=
      d_defect r t (lt_of_lt_of_le hq ht.1) (lt_of_le_of_lt ht.2 hR)
    have hm : AntitoneOn (defect r) (Icc q r) := by
      apply antitoneOn_of_hasDerivWithinAt_nonpos (f' := slope r) (convex_Icc q r)
      · exact fun t ht => (hd t ht).continuousAt.continuousWithinAt
      · exact fun t ht => (hd t (interior_subset ht)).hasDerivWithinAt
      · intro t ht
        have hmem : t ∈ Icc q r := interior_subset ht
        exact div_nonpos_of_nonpos_of_nonneg
          (mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hmem.2) (sq_nonneg _))
          (mul_nonneg (hq.le.trans hmem.1) (by linarith [hmem.2]))
    have hc := hm (left_mem_Icc.mpr h) (right_mem_Icc.mpr h) h
    rw [base] at hc
    exact sub_nonneg.mp hc

theorem angular_gap_lower (L S r q : ℝ) (hS : 0 < S) (hr : 0 < r) (hR : r < 1)
    (hq : 0 < q) (hQ : q < 1) :
    2*S*(q-r)^2 ≤ phase L (S*r) (S*(1-r)) -
       (S*r*(L+log q) + S*(1-r)*(L+log (1-q))) := by
  rw [exact_gap L S r q hS hr hR hq hQ]
  calc
    2*S*(q-r)^2 = S*(2*(q-r)^2) := by ring
    _ ≤ S*kl r q := mul_le_mul_of_nonneg_left (binary_pinsker r q hr hR hq hQ) hS.le

/-- Uniform upper bound using twice log(t) ≤ t−1, retaining the explicit
dependence on the tangent centre q near an endpoint. -/
theorem binary_upper (r q : ℝ) (hr : 0 < r) (hR : r < 1)
    (hq : 0 < q) (hQ : q < 1) : kl r q ≤ (q-r)^2/(q*(1-q)) := by
  have hs : 0 < 1-r := sub_pos.mpr hR
  have ht : 0 < 1-q := sub_pos.mpr hQ
  have h1 := Real.log_le_sub_one_of_pos (div_pos hr hq)
  have h2 := Real.log_le_sub_one_of_pos (div_pos hs ht)
  rw [Real.log_div hr.ne' hq.ne'] at h1
  rw [Real.log_div hs.ne' ht.ne'] at h2
  calc
    kl r q ≤ r*(r/q-1)+(1-r)*((1-r)/(1-q)-1) :=
      add_le_add (mul_le_mul_of_nonneg_left h1 hr.le) (mul_le_mul_of_nonneg_left h2 hs.le)
    _ = (q-r)^2/(q*(1-q)) := by field_simp [hq.ne',ht.ne']; ring

/-- At fixed S the exact angular window width is ∼ S^{-1/2} on compact
interior sectors: this is a pair of bounds on unwrapped phase, not a bound on
the exponential or on the double zero sum. -/
theorem angular_gap_sandwich (L S r q : ℝ) (hS : 0 < S) (hr : 0 < r) (hR : r < 1)
    (hq : 0 < q) (hQ : q < 1) :
    let z := phase L (S*r) (S*(1-r)) -
       (S*r*(L+log q)+S*(1-r)*(L+log (1-q)))
    2*S*(q-r)^2 ≤ z ∧ z ≤ S*((q-r)^2/(q*(1-q))) := by
  constructor
  · exact angular_gap_lower L S r q hS hr hR hq hQ
  · dsimp only
    rw [exact_gap L S r q hS hr hR hq hQ]
    exact mul_le_mul_of_nonneg_left (binary_upper r q hr hR hq hQ) hS.le

/-- Curvature of the log-phase once its elementary second partials are
written out, as a square divided by the positive radial weight. -/
theorem curvature (x y u v : ℝ) (hx : 0 < x) (hy : 0 < y) :
    (1/x - 1/(x+y))*u^2 - 2/(x+y)*u*v + (1/y-1/(x+y))*v^2 =
    (y*u-x*v)^2/(x*y*(x+y)) := by
  have hs : x+y ≠ 0 := (add_pos hx hy).ne'
  field_simp [hx.ne',hy.ne',hs]; ring

theorem curvature_det_zero (x y : ℝ) (hx : 0 < x) (hy : 0 < y) :
    (1/x-1/(x+y))*(1/y-1/(x+y)) - (1/(x+y))^2 = 0 := by
  have hs : x+y ≠ 0 := (add_pos hx hy).ne'
  field_simp [hx.ne',hy.ne',hs]; ring

end GoldbachPhase

#print axioms GoldbachPhase.exact_gap
#print axioms GoldbachPhase.binary_pinsker
#print axioms GoldbachPhase.angular_gap_lower
#print axioms GoldbachPhase.binary_upper
#print axioms GoldbachPhase.angular_gap_sandwich
#print axioms GoldbachPhase.curvature
#print axioms GoldbachPhase.curvature_det_zero
