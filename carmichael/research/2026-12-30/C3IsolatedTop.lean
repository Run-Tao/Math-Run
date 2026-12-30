import Std

/- Exact finite checks for the isolated-top graph argument.
   The input geometric constraints, genus formula, Hilbert asymptotic,
   determinant argument, and curve point estimates are not formalized. -/
namespace C3IsolatedTop

structure Cfg where
  d : Nat
  p : Nat
  q : Nat
  j : Nat
  x : Nat
  y : Nat
  deriving DecidableEq, Repr

def eDeg (c : Cfg) : Nat :=
  4*c.d - (2*c.p+c.q+c.j+2*c.x+2*c.y)

def admissible (c : Cfg) : Bool := decide (
  3 ≤ c.d ∧ c.d ≤ 5 ∧
  c.p*(c.p-1)+c.q*(c.q-1)+c.j*(c.j-1)
    +2*c.x*(c.x-1)+2*c.y*(c.y-1) ≤ (c.d-1)*(c.d-2)-2 ∧
  c.p+c.q≤c.d ∧ c.p+2*c.y≤c.d ∧
  c.q+c.x+c.y≤c.d ∧ c.q+c.j≤c.d ∧
  2*c.x≤c.d ∧ c.p+c.q+c.j+2*c.x≤2*c.d ∧ c.j≤c.q ∧
  c.d≤eDeg c ∧ eDeg c≤5)

def allCfg : List Cfg :=
  (List.range 6).flatMap fun d =>
  (List.range 6).flatMap fun p =>
  (List.range 6).flatMap fun q =>
  (List.range 6).flatMap fun j =>
  (List.range 6).flatMap fun x =>
  (List.range 6).map fun y => ⟨d,p,q,j,x,y⟩

theorem positive_genus_low_graph_classification :
  allCfg.filter admissible =
  [⟨3,1,1,0,1,1⟩, ⟨3,1,1,1,1,1⟩, ⟨4,2,2,1,1,1⟩] := by
  native_decide

/- Reduced enumeration is justified by the explicit line bounds
   p+q≤d, j≤q, 2x≤d, p+2y≤d. This second check uses kernel reduction. -/
def lineBoundCfg : List Cfg :=
  [3,4,5].flatMap fun d =>
  (List.range (d+1)).flatMap fun p =>
  (List.range (d-p+1)).flatMap fun q =>
  (List.range (q+1)).flatMap fun j =>
  (List.range (d/2+1)).flatMap fun x =>
  (List.range ((d-p)/2+1)).map fun y => ⟨d,p,q,j,x,y⟩

theorem line_bound_coverage (c : Cfg)
    (hd : 3≤c.d ∧ c.d≤5) (hpq : c.p+c.q≤c.d)
    (hj : c.j≤c.q) (hx : 2*c.x≤c.d) (hy : c.p+2*c.y≤c.d) :
    c ∈ lineBoundCfg := by
  simp only [lineBoundCfg, List.mem_flatMap, List.mem_map, List.mem_range]
  refine ⟨c.d, ?_, c.p, ?_, c.q, ?_, c.j, ?_, c.x, ?_, c.y, ?_, ?_⟩
  · simp
    omega
  · omega
  · omega
  · omega
  · omega
  · omega
  · cases c
    rfl

set_option maxRecDepth 20000 in
set_option maxHeartbeats 10000000 in
theorem positive_genus_low_graph_kernel_check :
  lineBoundCfg.filter admissible =
  [⟨3,1,1,0,1,1⟩, ⟨3,1,1,1,1,1⟩, ⟨4,2,2,1,1,1⟩] := by decide

theorem admissible_classification (c : Cfg) (h : admissible c = true) :
    c = ⟨3,1,1,0,1,1⟩ ∨ c = ⟨3,1,1,1,1,1⟩ ∨ c = ⟨4,2,2,1,1,1⟩ := by
  have hp := h
  simp only [admissible, decide_eq_true_eq] at hp
  rcases hp with ⟨hd1,hd2,hg,hpq,hy,hqxy,hqj,hx,hconic,hj,he1,he2⟩
  have hc := line_bound_coverage c ⟨hd1,hd2⟩ hpq hj hx hy
  have hm : c ∈ lineBoundCfg.filter admissible := List.mem_filter.mpr ⟨hc,h⟩
  rw [positive_genus_low_graph_kernel_check] at hm
  simpa using hm

theorem determinant_margin :
    50864 * (60000:Nat)^2 > 50625 * (60001:Nat)^2 := by decide

theorem high_degree_exponent_margin :
    (449:Nat)*10000 + 90 < 450*10000 := by decide

#print axioms positive_genus_low_graph_classification
#print axioms line_bound_coverage
#print axioms positive_genus_low_graph_kernel_check
#print axioms admissible_classification
#print axioms determinant_margin
#print axioms high_degree_exponent_margin
end C3IsolatedTop
