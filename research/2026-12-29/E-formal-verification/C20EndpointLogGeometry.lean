import Std
import Lean
set_option maxRecDepth 4096
set_option maxHeartbeats 2000000

namespace C20Endpoint

/- Pure scaled-integer log-coordinate geometry. No prime distribution
   or asymptotic measure/integration result is asserted here. -/

private theorem sum_ge_length_cutoff (g : Int) (xs : List Int)
    (h : ∀ x ∈ xs, g ≤ x) :
    (xs.length : Int) * g ≤ xs.sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx : g ≤ x := h x (by simp)
    have ht : ∀ y ∈ xs, g ≤ y := by
      intro y hy
      exact h y (by simp [hy])
    have hh := ih ht
    simp [List.sum_cons, Int.add_mul]
    omega

/-- At most 3 factors when 4 times the log cutoff exceeds the total budget.
    The odd squarefree rank restriction (one or three factors) is then exact. -/
theorem odd_rank_one_or_three (xs : List Int) (g L : Int)
    (hg : 0 ≤ g) (hcut : 4*g > L)
    (h : ∀ x ∈ xs, g ≤ x) (hs : xs.sum ≤ L)
    (hp : xs.length % 2 = 1) :
    xs.length = 1 ∨ xs.length = 3 := by
  have hlow := sum_ge_length_cutoff g xs h
  have hlen : xs.length < 4 := by
    by_cases hc : 4 ≤ xs.length
    · have hh : (4:Int) ≤ (xs.length:Int) := by omega
      have hm := Int.mul_le_mul_of_nonneg_right hh hg
      omega
    · omega
  omega

/-- True radial cutoff: three strict log lower bounds cannot fit
    if the *actual* product-log upper endpoint is at most their sum. -/
theorem strict_radial_no_triple (g R x y z : Int)
    (hx : g < x) (hy : g < y) (hz : g < z)
    (hR : x+y+z ≤ R) (hoff : R ≤ 3*g) : False := by omega

/-- Allow arbitrary strict thresholds. The strictness matters at equality. -/
theorem cutoff_mask_empty (g R : Int) (h : R ≤ 3*g) :
    ¬ ∃ x y z : Int, (g < x) ∧ (g < y) ∧ (g < z) ∧ (x+y+z ≤ R) := by
  intro he
  obtain ⟨x,y,z,hx,hy,hz,hR⟩ := he
  exact strict_radial_no_triple g R x y z hx hy hz hR h

/-- Translation removes all three lower walls. Weak inequalities describe
    inclusive lattice points; strict ones shift the integer cutoff by 1. -/
theorem simplex_translate (g R x y z : Int) :
    (g ≤ x ∧ g ≤ y ∧ g ≤ z ∧ x+y+z = R) ↔
    (0 ≤ x-g ∧ 0 ≤ y-g ∧ 0 ≤ z-g ∧
      (x-g)+(y-g)+(z-g) = R-3*g) := by omega

theorem strict_simplex_translate (g R x y z : Int) :
    (g < x ∧ g < y ∧ g < z ∧ x+y+z = R) ↔
    (0 ≤ x-g-1 ∧ 0 ≤ y-g-1 ∧ 0 ≤ z-g-1 ∧
      (x-g-1)+(y-g-1)+(z-g-1) = R-3*g-3) := by omega

/-- Exact clipped angular slack monotonicity without replacing log(m)
    by log(N): max(0,R-3g)/R ≤ max(0,L-3g)/L. -/
theorem angular_slack_fraction (g R L : Int)
    (hg : 0 ≤ g) (hR : 0 < R) (hRL : R ≤ L) :
    L * max 0 (R - 3*g) ≤ R * max 0 (L - 3*g) := by
  by_cases hsmall : R ≤ 3*g
  · rw [Int.max_eq_left (show R-3*g ≤ 0 by omega), Int.mul_zero]
    exact Int.mul_nonneg (by omega) (Int.le_max_left _ _)
  · have hr : 0 ≤ R-3*g := by omega
    have hl : 0 ≤ L-3*g := by omega
    rw [Int.max_eq_right hr, Int.max_eq_right hl, Int.mul_sub, Int.mul_sub]
    have hm := Int.mul_le_mul_of_nonneg_right hRL (show 0 ≤ 3*g by omega)
    rw [Int.mul_comm L R]
    omega

/-- Explicit lattice grid for slack at most n. The appended layer
    has unique points (i,n+1-i), and all previous layers have lower sum. -/
def triGrid : Nat → List (Nat × Nat)
  | 0 => [(0,0)]
  | n+1 => triGrid n ++ (List.range (n+2)).map (fun i => (i,n+1-i))

private theorem edge_mem (n x y : Nat) :
    (x,y) ∈ ((List.range (n+1)).map fun i => (i,n-i)) ↔ x+y=n := by
  simp only [List.mem_map, List.mem_range, Prod.mk.injEq]
  constructor
  · rintro ⟨i, hi, hi1, hi2⟩
    omega
  · intro h
    exact ⟨x, by omega, rfl, by omega⟩

theorem tri_grid_membership (n x y : Nat) :
    (x,y) ∈ triGrid n ↔ x+y ≤ n := by
  induction n with
  | zero => simp [triGrid]
  | succ n ih =>
    simp [triGrid, ih, edge_mem]
    omega

private theorem edge_nodup (n : Nat) :
    ((List.range (n+1)).map fun i => (i,n-i)).Nodup := by
  apply List.Pairwise.map (fun i : Nat => (i,n-i)) _ List.nodup_range
  intro x y h hxy
  exact h (congrArg Prod.fst hxy)

theorem tri_grid_nodup (n : Nat) : (triGrid n).Nodup := by
  induction n with
  | zero => simp [triGrid]
  | succ n ih =>
    rw [triGrid]
    change List.Pairwise (fun a b => a ≠ b) (_ ++ _)
    rw [List.pairwise_append]
    refine ⟨ih, edge_nodup (n+1), ?_⟩
    intro p hp q hq heq
    subst q
    have h1 := (tri_grid_membership n p.1 p.2).mp hp
    have h2 := (edge_mem (n+1) p.1 p.2).mp hq
    omega

/-- Exactly (n+1)(n+2)/2 triples at slack n:
    the third offset is uniquely n-i-j. -/
theorem tri_grid_exact_count (n : Nat) :
    2 * (triGrid n).length = (n+1)*(n+2) := by
  induction n with
  | zero => decide
  | succ n ih =>
    simp only [triGrid, List.length_append, List.length_map, List.length_range]
    rw [Nat.mul_add, ih]
    simp only [Nat.succ_eq_add_one, Nat.add_mul, Nat.mul_add]
    omega

/-- True radial-shell count: the lattice union of all angular
    triangles from slack 0..n (each marked by its radius). -/
def radialGrid : Nat → List (Nat × (Nat × Nat))
  | 0 => (triGrid 0).map (fun p => (0,p))
  | n+1 => radialGrid n ++ (triGrid (n+1)).map (fun p => (n+1,p))

theorem radial_grid_membership (n r x y : Nat) :
    (r,(x,y)) ∈ radialGrid n ↔ r ≤ n ∧ x+y ≤ r := by
  induction n with
  | zero =>
    simp [radialGrid, triGrid]
    omega
  | succ n ih =>
    simp only [radialGrid, List.mem_append, ih, List.mem_map, Prod.mk.injEq]
    constructor
    · intro h
      cases h with
      | inl h => omega
      | inr h =>
        obtain ⟨p,hp,hr,hxy⟩ := h
        subst p
        have hh := (tri_grid_membership (n+1) x y).mp hp
        omega
    · intro h
      by_cases hr : r ≤ n
      · exact Or.inl ⟨hr,h.2⟩
      · have hr' : n+1=r := by omega
        exact Or.inr ⟨(x,y), (tri_grid_membership (n+1) x y).mpr (by omega), hr', rfl⟩

theorem radial_grid_exact_count (n : Nat) :
    6*(radialGrid n).length = (n+1)*(n+2)*(n+3) := by
  induction n with
  | zero => decide
  | succ n ih =>
    simp only [radialGrid, List.length_append, List.length_map]
    rw [Nat.mul_add, ih]
    have ht := tri_grid_exact_count (n+1)
    simp only [Nat.succ_eq_add_one, Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one] at ht ⊢
    omega

/-- Each radial tag and angular lattice point occurs exactly once. -/
theorem radial_grid_nodup (n : Nat) : (radialGrid n).Nodup := by
  induction n with
  | zero => simp [radialGrid, triGrid]
  | succ n ih =>
    rw [radialGrid]
    change List.Pairwise (fun a b => a ≠ b) (_ ++ _)
    rw [List.pairwise_append]
    refine ⟨ih, ?_, ?_⟩
    · apply List.Pairwise.map (fun p : Nat × Nat => (n+1,p)) _ (tri_grid_nodup (n+1))
      intro x y h hxy
      exact h (congrArg Prod.snd hxy)
    · intro p hp q hq heq
      subst q
      have h1 := (radial_grid_membership n p.1 p.2.1 p.2.2).mp hp
      obtain ⟨r,hr,h⟩ := List.mem_map.mp hq
      have h2 := congrArg Prod.fst h
      omega

/-- The linear centered product term vanishes *exactly* on the
    fixed-sum simplex. This is the algebra underlying the O(w²)
    relative correction to the quadratic angular area. -/
theorem centered_product_cancellation (c u v w : Int)
    (hz : u+v+w=0) :
    (c+u)*(c+v)*(c+w) =
      c*c*c + c*(u*v+u*w+v*w) + u*v*w := by
  have h0 : c*c*(u+v+w)=0 := by rw [hz, Int.mul_zero]
  simp only [Int.mul_add, Int.add_mul, Int.mul_assoc] at h0 ⊢
  simp only [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc] at h0 ⊢
  omega

private theorem int_mul_magnitude (a b d e : Int)
    (ha : -d ≤ a ∧ a ≤ d) (hb : -e ≤ b ∧ b ≤ e)
    (he : 0 ≤ e) :
    -(d*e) ≤ a*b ∧ a*b ≤ d*e := by
  by_cases h : 0 ≤ a
  · have h1 := Int.mul_le_mul_of_nonneg_left hb.1 h
    have h2 := Int.mul_le_mul_of_nonneg_left hb.2 h
    have h3 := Int.mul_le_mul_of_nonneg_right ha.2 he
    rw [Int.mul_neg] at h1
    omega
  · have hna : 0 ≤ -a := by omega
    have h1 := Int.mul_le_mul_of_nonneg_left hb.1 hna
    have h2 := Int.mul_le_mul_of_nonneg_left hb.2 hna
    have h3 := Int.mul_le_mul_of_nonneg_right (show -a ≤ d by omega) he
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg] at h1 h2 h3
    omega

/-- Uniform finite quadratic-product error on the centered simplex:
    |xyz-c^3| ≤ 3c d² + d³ whenever x,y,z within d of c.
    Scaling common denominators gives the rational-coordinate result. -/
theorem centered_product_second_order (c u v w d : Int)
    (hc : 0 ≤ c) (hd : 0 ≤ d) (hz : u+v+w=0)
    (hu : -d ≤ u ∧ u ≤ d) (hv : -d ≤ v ∧ v ≤ d)
    (hw : -d ≤ w ∧ w ≤ d) :
    let E := 3*c*(d*d)+d*d*d;
    -E ≤ (c+u)*(c+v)*(c+w)-c*c*c ∧
      (c+u)*(c+v)*(c+w)-c*c*c ≤ E := by
  dsimp
  rw [centered_product_cancellation c u v w hz]
  have huv := int_mul_magnitude u v d d hu hv hd
  have huw := int_mul_magnitude u w d d hu hw hd
  have hvw := int_mul_magnitude v w d d hv hw hd
  have htri := int_mul_magnitude (u*v) w (d*d) d huv hw hd
  have htl : -(3*(d*d)) ≤ u*v+u*w+v*w := by omega
  have htu : u*v+u*w+v*w ≤ 3*(d*d) := by omega
  have h1 := Int.mul_le_mul_of_nonneg_left htl hc
  have h2 := Int.mul_le_mul_of_nonneg_left htu hc
  rw [Int.mul_neg] at h1
  rw [←Int.mul_assoc c 3 (d*d), Int.mul_comm c 3] at h1 h2
  omega

private theorem pullConst3 (a b c d : Int) : a*(b*(c*d))=d*(a*(b*c)) := by ac_rfl

/-- Exact integer AM-GM deficit in gap coordinates
    x=a, y=a+u, z=a+u+v (with nonnegative gaps).
    Used for the lower angular density 1/(xyz) ≥ 27/S³. -/
theorem ordered_simplex_product_deficit (a u v : Int) :
    (a+(a+u)+(a+u+v))*(a+(a+u)+(a+u+v))*(a+(a+u)+(a+u+v))
      -27*(a*(a+u)*(a+u+v)) =
      9*a*(u*u+u*v+v*v)+(2*u+v)*(2*u+v)*(2*u+v) := by
  simp only [Int.mul_add, Int.add_mul, Int.mul_assoc]
  simp only [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
  simp only [Int.reduceMul]
  simp only [pullConst3 _ _ _ 2, pullConst3 _ _ _ 4, pullConst3 _ _ _ 8,
    pullConst3 _ _ _ 9, pullConst3 _ _ _ 27]
  omega

theorem ordered_simplex_amgm (a u v : Int)
    (ha : 0 ≤ a) (hu : 0 ≤ u) (hv : 0 ≤ v) :
    27*(a*(a+u)*(a+u+v)) ≤
      (a+(a+u)+(a+u+v))*(a+(a+u)+(a+u+v))*(a+(a+u)+(a+u+v)) := by
  have h := ordered_simplex_product_deficit a u v
  have hq : 0 ≤ u*u+u*v+v*v := by
    have h1 := Int.mul_nonneg hu hu
    have h2 := Int.mul_nonneg hu hv
    have h3 := Int.mul_nonneg hv hv
    omega
  have h1 := Int.mul_nonneg (show 0 ≤ 9*a by omega) hq
  have hp : 0 ≤ 2*u+v := by omega
  have h2 := Int.mul_nonneg (Int.mul_nonneg hp hp) hp
  omega

end C20Endpoint
