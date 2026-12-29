import Std

/-!
A34/A35: finite, exact integer congruence geometry. No prime-density,
conductor, oscillatory, or asymptotic estimate is asserted.
-/
namespace GoldbachENear

/-- A signed multiple strictly between -d and d is zero. -/
theorem smallMultiple {d u : Int} (h : d ∣ u) (lo : -d < u) (hi : u < d) : u = 0 := by
  by_cases hp : 0 < u
  · have := Int.le_of_dvd hp h
    omega
  · by_cases hn : u < 0
    · have := Int.le_of_dvd (show 0 < -u by omega) (Int.dvd_neg.mpr h)
      omega
    · omega

/-- Same residue in a near pair at large modulus means the exact diagonal. -/
theorem positiveNearDiagonal {z w d H : Int} (hlarge : H < d) (hlo : -H ≤ z-w) (hhi : z-w ≤ H) (hz : d ∣ z-w) : z=w := by
  have := smallMultiple hz (by omega) (by omega)
  omega

/-- Negative near congruence: 2z lies within H of an actual multiple of d. -/
theorem negativeNearLocation {z w d H : Int} (hlo : -H ≤ z-w) (hhi : z-w ≤ H)
    (hz : d ∣ z+w) : ∃ k : Int, -H ≤ 2*z-k*d ∧ 2*z-k*d ≤ H := by
  obtain ⟨k,hk⟩ := hz
  refine ⟨k, ?_⟩
  rw [Int.mul_comm k d]
  omega

/-- Two entries of the same residue class differ by a multiple of d. -/
theorem subtractResidues {a b d r : Int} (ha : d ∣ a-r) (hb : d ∣ b-r) : d ∣ b-a := by
  have he : b-a=(b-r)-(a-r) := by omega
  rw [he]
  exact Int.dvd_sub hb ha

/-- A short closed window contains at most one negative-congruence partner. -/
theorem negativeNearUnique {z u v d H : Int} (hd : 2*H < d)
    (h1 : -H ≤ z-u) (h2 : z-u ≤ H) (h3 : -H ≤ z-v) (h4 : z-v ≤ H)
    (hu : d ∣ z+u) (hv : d ∣ z+v) : u=v := by
  have he : u-v=(z+u)-(z+v) := by omega
  have h : d ∣ u-v := he ▸ (Int.dvd_sub hu hv)
  have := smallMultiple h (by omega) (by omega)
  omega

/-- A sorted row in one residue class consumes at least d of length per gap. -/
theorem rowSpan (d r hi : Int) (xs : List Int) (a : Int)
    (hs : (a::xs).Pairwise (· < ·))
    (hu : ∀ z ∈ a::xs, z ≤ hi)
    (hr : ∀ z ∈ a::xs, d ∣ z-r) :
    a+(xs.length:Int)*d ≤ hi := by
  induction xs generalizing a with
  | nil => simpa using hu a (by simp)
  | cons b xs ih =>
    have hs' := List.pairwise_cons.mp hs
    have H : a < b := hs'.1 b (by simp)
    have hab : d ∣ b-a := subtractResidues (hr a (by simp)) (hr b (by simp))
    have hgap : d ≤ b-a := Int.le_of_dvd (by omega) hab
    have hind := ih b hs'.2
      (fun z hz => hu z (List.mem_cons_of_mem a hz))
      (fun z hz => hr z (List.mem_cons_of_mem a hz))
    have he : ((b::xs).length:Int)=(xs.length:Int)+1 := by simp
    rw [he, Int.add_mul, Int.one_mul]
    omega

/-- Exact ceiling on the number of distinct congruent candidates in [lo,hi],
expressed for any increasing enumeration of such a row. -/
theorem rowCardinality {d r lo hi a : Int} (hd : 0<d) (xs : List Int)
    (hs : (a::xs).Pairwise (· < ·))
    (hrange : ∀ z ∈ a::xs, lo ≤ z ∧ z ≤ hi)
    (hr : ∀ z ∈ a::xs, d ∣ z-r) :
    ((a::xs).length:Int) ≤ 1+(hi-lo)/d := by
  have hl := (hrange a (by simp)).1
  have hw := rowSpan d r hi xs a hs (fun z hz => (hrange z hz).2) hr
  have hq := (Int.le_ediv_iff_mul_le hd).mpr (show (xs.length:Int)*d ≤ hi-lo by omega)
  have he : ((a::xs).length:Int)=(xs.length:Int)+1 := by simp
  omega

/-- Co-primality is unconditional integer gcd=1, not a prime-distribution hypothesis. -/
theorem cancelCoprimeRight {d a l : Int} (hc : d.natAbs.gcd l.natAbs = 1)
    (h : d ∣ a*l) : d ∣ a := by
  apply Int.natAbs_dvd_natAbs.mp
  have hh := Int.natAbs_dvd_natAbs.mpr h
  rw [Int.natAbs_mul] at hh
  have hh' := Nat.dvd_mul_gcd_iff_dvd_mul.mpr hh
  simpa [hc] using hh'

/-- A35 common prime (in fact any coprime multiplier) already at d≥V:
the positive congruence is diagonal. -/
theorem commonMultiplierDiagonal {d l v w V : Int} (hc : d.natAbs.gcd l.natAbs=1)
    (h : d ∣ (v-w)*l) (hv : 0<v) (hw : 0<w) (hV : v≤V) (hW : w≤V)
    (hd : V≤d) : v=w := by
  have hh := cancelCoprimeRight hc h
  have := smallMultiple hh (by omega) (by omega)
  omega

/-- Same regime, negative congruence impossible for positive v,w. -/
theorem commonMultiplierNoNegative {d l v w V : Int} (hc : d.natAbs.gcd l.natAbs=1)
    (hv : 0<v) (hw : 0<w) (hV : v≤V) (hW : w≤V) (hd : 2*V<d) :
    ¬ d ∣ (v+w)*l := by
  intro h
  have hh := cancelCoprimeRight hc h
  have := smallMultiple hh (by omega) (by omega)
  omega

/-- Gcd reduction of signed resonance. Use the signed integer m to cover both signs. -/
theorem gcdDividesIndex {v w l m k d : Int}
    (hc : (v.gcd w).gcd d.natAbs = 1)
    (h : v*l + w*m = k*d) : (v.gcd w : Int) ∣ k := by
  have hv : (v.gcd w : Int) ∣ v := Int.gcd_dvd_left
  have hw : (v.gcd w : Int) ∣ w := Int.gcd_dvd_right
  have hh := Int.dvd_add
    (Int.dvd_trans hv (Int.dvd_mul_right v l))
    (Int.dvd_trans hw (Int.dvd_mul_right w m))
  rw [h] at hh
  exact cancelCoprimeRight (by simpa using hc) hh

/-- Existence criterion, with no loss or missing parity condition: w is determined by k. -/
theorem negativeWindowIff {z d H : Int} :
    (∃ w : Int, -H ≤ z-w ∧ z-w ≤ H ∧ d ∣ z+w) ↔
    (∃ k : Int, -H ≤ 2*z-k*d ∧ 2*z-k*d ≤ H) := by
  constructor
  · rintro ⟨w,hl,hu,h⟩
    exact negativeNearLocation hl hu h
  · rintro ⟨k,hl,hu⟩
    refine ⟨k*d-z, by omega, by omega, k, ?_⟩
    rw [Int.mul_comm d k]
    omega

/-- At d=2V the excluded negative congruence can actually occur. -/
theorem negativeEndpoint (V : Int) : 2*V ∣ (V+V)*1 := by
  refine ⟨1, ?_⟩
  omega

/-- For a fixed resonance center m, at most H+1 distinct z can lie in its window.
The factor 2 in 2z-m saves a factor two compared with counting all integers in [-H,H]. -/
theorem clusterBound (m H : Int) (h0 : 0≤H) (zs : List Int)
    (hs : zs.Pairwise (· < ·)) (hw : ∀ z ∈ zs, -H ≤ 2*z-m ∧ 2*z-m ≤ H) :
    (zs.length:Int) ≤ H+1 := by
  cases zs with
  | nil => simp; omega
  | cons a zs =>
    have ha := hw a (by simp)
    have hh := rowSpan 1 0 (a+H) zs a hs
      (fun z hz => by have hh := hw z hz; omega)
      (fun z _ => Int.one_dvd _)
    simp at hh
    have he : ((a::zs).length:Int)=(zs.length:Int)+1 := by simp
    omega

/-- Total cardinality of the listed resonance fibers (with multiplicity between fibers). -/
def visits (fiber : Int → List Int) : List Int → Int
  | [] => 0
  | x::xs => ((fiber x).length : Int) + visits fiber xs

theorem visitsBound (fiber : Int → List Int) (cap : Int) (ms : List Int)
    (hc : ∀ m ∈ ms, ((fiber m).length:Int) ≤ cap) :
    visits fiber ms ≤ (ms.length:Int)*cap := by
  induction ms with
  | nil => simp [visits]
  | cons m xs ih =>
    have h1 := hc m (by simp)
    have h2 := ih (fun y hy => hc y (List.mem_cons_of_mem m hy))
    have he : ((m::xs).length:Int)=(xs.length:Int)+1 := by simp
    rw [visits,he,Int.add_mul,Int.one_mul]
    omega

/-- Sharp-scale fully finite grouped bound for the negative near-congruence support.
The nonempty fibers list distinct z with 2z near their center, in a global interval
[lo,hi]. Centers are strictly increasing multiples of d. The result bounds the sum
of fiber lengths, even if the same z belongs to more than one fiber. -/
theorem negativeSupportCardinality (d H lo hi m : Int) (ms : List Int) (fiber : Int → List Int)
    (hd : 0<d) (hH : 0≤H)
    (hs : (m::ms).Pairwise (· < ·)) (hm : ∀ c ∈ m::ms, d ∣ c)
    (hn : ∀ c ∈ m::ms, ∃ z, z ∈ fiber c)
    (hf : ∀ c ∈ m::ms, (fiber c).Pairwise (· < ·))
    (hw : ∀ c ∈ m::ms, ∀ z ∈ fiber c, lo ≤ z ∧ z ≤ hi ∧ -H ≤ 2*z-c ∧ 2*z-c ≤ H) :
    visits fiber (m::ms) ≤ (1+(2*(hi-lo)+2*H)/d)*(H+1) := by
  have hsize := rowCardinality (r:=0) (lo:=2*lo-H) (hi:=2*hi+H) hd ms hs
    (fun c hc => by
      obtain ⟨z,hz⟩ := hn c hc
      have h := hw c hc z hz
      omega)
    (fun c hc => by simpa using hm c hc)
  have he : 2*hi+H-(2*lo-H)=2*(hi-lo)+2*H := by omega
  rw [he] at hsize
  have hfib := visitsBound fiber (H+1) (m::ms)
    (fun c hc => clusterBound c H hH (fiber c) (hf c hc) (fun z hz => (hw c hc z hz).2.2))
  exact Int.le_trans hfib (Int.mul_le_mul_of_nonneg_right hsize (by omega))
end GoldbachENear
