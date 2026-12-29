import Std
import Lean
set_option maxHeartbeats 4000000
set_option maxRecDepth 8192

namespace PR4AuditCubic

/- Independent correction/audit, not an edit to PR4. We use arbitrary
   scaled integer log positions and exact integer cubic observables. -/

def cube (x : Int) : Int := x*x*x

def triples5 (a b c d e : Int) : Int :=
  a*b*c+a*b*d+a*b*e+a*c*d+a*c*e+a*d*e+
  b*c*d+b*c*e+b*d*e+c*d*e

def P2cube (s a b c d e : Int) : Int :=
  cube (s-a-b-c-d-e)
  -(cube (s-a-b)+cube (s-a-c)+cube (s-a-d)+cube (s-a-e)+
    cube (s-b-c)+cube (s-b-d)+cube (s-b-e)+cube (s-c-d)+cube (s-c-e)+cube (s-d-e))
  +3*(cube (s-a)+cube (s-b)+cube (s-c)+cube (s-d)+cube (s-e))-6*cube s

private theorem pullConst3 (a b c d : Int) : a*(b*(c*d))=d*(a*(b*c)) := by ac_rfl
private theorem pullConst2 (a b c : Int) : a*(b*c)=c*(a*b) := by ac_rfl

/-- EXACT signed cubic change for arbitrary five active coordinates.
    All pure and pair-supported monomials cancel; the triple-supported
    monomials remain with coefficient -6. The sign is not an estimate. -/
theorem P2_cubic_identity (s a b c d e : Int) :
    P2cube s a b c d e= -6*triples5 a b c d e := by
  simp only [P2cube,triples5,cube,Int.mul_sub,Int.sub_mul,Int.add_mul,Int.mul_add,Int.mul_assoc]
  simp only [Int.mul_comm,Int.mul_left_comm,Int.mul_assoc]
  simp only [pullConst3 _ _ _ 3,pullConst3 _ _ _ 6,pullConst3 _ _ _ (-6)]
  omega

def pairs3 (a b c : Int) : Int := a*b+a*c+b*c

def P1cube (s a b c : Int) : Int :=
  -cube (s-a-b-c)+cube (s-a)+cube (s-b)+cube (s-c)-2*cube s

/-- The rank-three P1 trade has a different cubic cross term.
    In the single-active chamber every pair product is zero, giving
    exactly zero (not merely a small signed remainder). -/
theorem P1_cubic_identity (s a b c : Int) :
    P1cube s a b c= -3*(2*s-(a+b+c))*pairs3 a b c-3*(a*b*c) := by
  simp only [P1cube,pairs3,cube,Int.mul_sub,Int.sub_mul,Int.add_mul,Int.mul_add,Int.mul_assoc,Int.neg_mul,Int.mul_neg]
  simp only [Int.mul_comm,Int.mul_left_comm,Int.mul_assoc]
  simp only [Int.reduceMul]
  simp only [pullConst3 _ _ _ 2,pullConst3 _ _ _ 3,pullConst3 _ _ _ 6]
  omega

theorem P1_single_active_zero (s a b c : Int) (hab : a*b=0)
    (hac : a*c=0) (hbc : b*c=0) :
    P1cube s a b c=0 := by
  rw [P1_cubic_identity]
  simp [pairs3,hab,hac,hbc,Int.mul_assoc]

/-- Conversely, in the nonnegative chamber 2s>sum(w), any
    two simultaneously active coordinates force nonzero P1 cubic
    change. This strict extra assumption is made explicit. -/
theorem P1_cubic_zero_iff (s a b c : Int)
    (ha : 0≤a) (hb : 0≤b) (hc : 0≤c) (hwall : a+b+c<2*s) :
    P1cube s a b c=0 ↔ a*b=0 ∧ a*c=0 ∧ b*c=0 := by
  constructor
  · intro h
    rw [P1_cubic_identity] at h
    have hab := Int.mul_nonneg ha hb
    have hac := Int.mul_nonneg ha hc
    have hbc := Int.mul_nonneg hb hc
    have ht := Int.mul_nonneg hab hc
    have hp : 0≤pairs3 a b c := by unfold pairs3; omega
    by_cases hz : pairs3 a b c=0
    · unfold pairs3 at hz
      omega
    · have hpos := Int.mul_pos (show 0<3*(2*s-(a+b+c)) by omega)
          (show 0<pairs3 a b c by omega)
      have he : -3*(2*s-(a+b+c))*pairs3 a b c =
          -(3*(2*s-(a+b+c))*pairs3 a b c) := by
        simp [Int.neg_mul]
      rw [he] at h
      omega
  · rintro ⟨hab,hac,hbc⟩
    exact P1_single_active_zero s a b c hab hac hbc

private theorem triple_lower (a b c g : Int)
    (hg : 0≤g) (ha : g≤a) (hb : g≤b) (hc : g≤c) :
    g*g*g≤a*b*c := by
  have h1 := Int.mul_le_mul_of_nonneg_right ha hg
  have h2 := Int.mul_le_mul_of_nonneg_left hb (show 0≤a by omega)
  have h3 : g*g≤a*b := Int.le_trans h1 h2
  have h4 := Int.mul_le_mul_of_nonneg_right h3 hg
  have h5 := Int.mul_le_mul_of_nonneg_left hc
    (Int.mul_nonneg (show 0≤a by omega) (show 0≤b by omega))
  exact Int.le_trans h4 h5

private theorem triples4_floor (a b c d e g : Int)
    (hg : 0≤g) (ha : g≤a) (hb : g≤b) (hc : g≤c) (hd : g≤d) (he : 0≤e) :
    4*(g*g*g)≤triples5 a b c d e := by
  have h1 := triple_lower a b c g hg ha hb hc
  have h2 := triple_lower a b d g hg ha hb hd
  have h3 := triple_lower a c d g hg ha hc hd
  have h4 := triple_lower b c d g hg hb hc hd
  have ae := Int.mul_nonneg (show 0≤a by omega) (show 0≤b by omega)
  have ac := Int.mul_nonneg (show 0≤a by omega) (show 0≤c by omega)
  have ad := Int.mul_nonneg (show 0≤a by omega) (show 0≤d by omega)
  have bc := Int.mul_nonneg (show 0≤b by omega) (show 0≤c by omega)
  have bd := Int.mul_nonneg (show 0≤b by omega) (show 0≤d by omega)
  have cd := Int.mul_nonneg (show 0≤c by omega) (show 0≤d by omega)
  have h5 := Int.mul_nonneg ae he
  have h6 := Int.mul_nonneg ac he
  have h7 := Int.mul_nonneg ad he
  have h8 := Int.mul_nonneg bc he
  have h9 := Int.mul_nonneg bd he
  have h10 := Int.mul_nonneg cd he
  unfold triples5
  omega

private theorem triples5_drop_a (a b c d e : Int) : triples5 a b c d e=triples5 b c d e a := by
  unfold triples5; ac_rfl
private theorem triples5_drop_b (a b c d e : Int) : triples5 a b c d e=triples5 a c d e b := by
  unfold triples5; ac_rfl
private theorem triples5_drop_c (a b c d e : Int) : triples5 a b c d e=triples5 a b d e c := by
  unfold triples5; ac_rfl
private theorem triples5_drop_d (a b c d e : Int) : triples5 a b c d e=triples5 a b c e d := by
  unfold triples5; ac_rfl

/-- ANY four of the five active coordinates ≥g≥0 force
    P2 cubic change ≤ -24 g³, independently of the fifth position. -/
theorem P2_four_active_floor (s a b c d e g : Int)
    (hg : 0≤g) (hn : 0≤a ∧ 0≤b ∧ 0≤c ∧ 0≤d ∧ 0≤e)
    (hfour :
      (g≤a ∧ g≤b ∧ g≤c ∧ g≤d) ∨
      (g≤a ∧ g≤b ∧ g≤c ∧ g≤e) ∨
      (g≤a ∧ g≤b ∧ g≤d ∧ g≤e) ∨
      (g≤a ∧ g≤c ∧ g≤d ∧ g≤e) ∨
      (g≤b ∧ g≤c ∧ g≤d ∧ g≤e)) :
    P2cube s a b c d e≤ -24*(g*g*g) := by
  have h : 4*(g*g*g)≤triples5 a b c d e := by
    rcases hfour with h|h|h|h|h
    · exact triples4_floor a b c d e g hg h.1 h.2.1 h.2.2.1 h.2.2.2 hn.2.2.2.2
    · rw [triples5_drop_d]
      exact triples4_floor a b c e d g hg h.1 h.2.1 h.2.2.1 h.2.2.2 hn.2.2.2.1
    · rw [triples5_drop_c]
      exact triples4_floor a b d e c g hg h.1 h.2.1 h.2.2.1 h.2.2.2 hn.2.2.1
    · rw [triples5_drop_b]
      exact triples4_floor a c d e b g hg h.1 h.2.1 h.2.2.1 h.2.2.2 hn.2.1
    · rw [triples5_drop_a]
      exact triples4_floor b c d e a g hg h.1 h.2.1 h.2.2.1 h.2.2.2 hn.1
  rw [P2_cubic_identity]
  omega

/- Actual kernel witness for the equal five-point configuration;
   merely polynomial identities alone are not enough to audit a
   claimed cube of the truncated ramp. -/
def pos (t : Int) : Int := max 0 t

def ramp : List Int→Int→Int
  | [],t => pos t
  | a::as,t => ramp as t-ramp as (t-a)

private theorem ramp_supported (xs : List Int) (hn : ∀ a∈xs,0≤a)
    (t : Int) (ht : t≤0) : ramp xs t=0 := by
  induction xs generalizing t with
  | nil => simp [ramp,pos,Int.max_eq_left ht]
  | cons a xs ih =>
    have ha := hn a (by simp)
    have hx : ∀ a∈xs,0≤a := by intro b hb; exact hn b (by simp [hb])
    simp only [ramp,ih hx t ht,ih hx (t-a) (by omega)]
    decide

private theorem ramp_no_shift (xs : List Int) (hn : ∀ a∈xs,0≤a)
    (t : Int) (h : ∀ a∈xs,t≤a) : ramp xs t=pos t := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    have ha := h a (by simp)
    have hx : ∀ a∈xs,0≤a := by intro b hb; exact hn b (by simp [hb])
    have h1 := ih hx (by intro b hb; exact h b (by simp [hb]))
    rw [ramp,h1,ramp_supported xs hx (t-a) (by omega),Int.sub_zero]

/-- Arbitrary indexed list where all pair sums of DIFFERENT slots
    exceed threshold: only empty and singleton divisor terms activate.
    No artificial self-pair bound is imposed. -/
theorem single_active_ramp (xs : List Int) (t : Int)
    (hn : ∀ a∈xs,0≤a)
    (hpair : List.Pairwise (fun a b=>t≤a+b) xs) :
    ramp xs t=pos t-(xs.map (fun a=>pos (t-a))).sum := by
  induction xs with
  | nil => simp [ramp]
  | cons a xs ih =>
    have hp := List.pairwise_cons.mp hpair
    have hx : ∀ b∈xs,0≤b := by intro b hb; exact hn b (by simp [hb])
    have hno : ∀ b∈xs,t-a≤b := by intro b hb; have := hp.1 b hb; omega
    have h1 := ih hx hp.2
    have h2 := ramp_no_shift xs hx (t-a) hno
    simp only [ramp,List.map_cons,List.sum_cons,h1,h2]
    omega

def actualP2cube (L s a b c d e : Int) : Int :=
  cube (ramp [a,b,c,d,e] s)
  -(cube (ramp [a,b,L-a-b] s)+cube (ramp [a,c,L-a-c] s)+
    cube (ramp [a,d,L-a-d] s)+cube (ramp [a,e,L-a-e] s)+
    cube (ramp [b,c,L-b-c] s)+cube (ramp [b,d,L-b-d] s)+
    cube (ramp [b,e,L-b-e] s)+cube (ramp [c,d,L-c-d] s)+
    cube (ramp [c,e,L-c-e] s)+cube (ramp [d,e,L-d-e] s))
  +3*(cube (ramp [a,L-a] s)+cube (ramp [b,L-b] s)+
    cube (ramp [c,L-c] s)+cube (ramp [d,L-d] s)+cube (ramp [e,L-e] s))
  -6*cube (ramp [L] s)

private theorem short_triple (s x y z : Int)
    (hs : 0≤s) (hx : 0≤x) (hy : 0≤y)
    (hxy : s≤x+y) (hz : s≤z) :
    ramp [x,y,z] s=s-pos (s-x)-pos (s-y) := by
  have h1 := single_active_ramp [x,y,z] s
    (by intro a ha; simp at ha; rcases ha with h|h|h <;> omega)
    (by simp [List.pairwise_cons]; omega)
  simp only [List.map_cons,List.sum_cons,List.map_nil,List.sum_nil,Int.add_zero] at h1
  have hz' : pos (s-z)=0 := by unfold pos; exact Int.max_eq_left (by omega)
  have hs' : pos s=s := by unfold pos; exact Int.max_eq_right hs
  rw [hz',hs',Int.add_zero] at h1
  omega

private theorem short_semiprime (s x z : Int)
    (hs : 0≤s) (hx : 0≤x) (hz : s≤z) :
    ramp [x,z] s=s-pos (s-x) := by
  have h1 := single_active_ramp [x,z] s
    (by intro a ha; simp at ha; rcases ha with h|h <;> omega)
    (by simp [List.pairwise_cons]; omega)
  simp only [List.map_cons,List.sum_cons,List.map_nil,List.sum_nil,Int.add_zero] at h1
  have hz' : pos (s-z)=0 := by unfold pos; exact Int.max_eq_left (by omega)
  have hs' : pos s=s := by unfold pos; exact Int.max_eq_right hs
  rw [hz',hs',Int.add_zero] at h1
  exact h1

private theorem short_prime (s z : Int) (hs : 0≤s) (hz : s≤z) :
    ramp [z] s=s := by simp [ramp,pos,Int.max_eq_right hs,Int.max_eq_left (show s-z≤0 by omega)]

/-- Actual P2 signed cubic identity on the full appropriate
    single-active packet chamber. Pairwise lower bounds and
    complements above threshold are explicitly required. -/
theorem actual_P2_cubic_general (L s a b c d e : Int)
    (hs : 0≤s) (hL : s≤L)
    (hn : ∀ x∈([a,b,c,d,e]:List Int),0≤x)
    (hp : List.Pairwise (fun x y=>s≤x+y) [a,b,c,d,e])
    (hpc : List.Pairwise (fun x y=>s≤L-x-y) [a,b,c,d,e])
    (hsc : ∀ x∈([a,b,c,d,e]:List Int),s≤L-x) :
    actualP2cube L s a b c d e=
      -6*triples5 (pos (s-a)) (pos (s-b)) (pos (s-c)) (pos (s-d)) (pos (s-e)) := by
  have hfull := single_active_ramp [a,b,c,d,e] s hn hp
  simp only [List.map_cons,List.sum_cons,List.map_nil,List.sum_nil,Int.add_zero] at hfull
  have hs' : pos s=s := by unfold pos; exact Int.max_eq_right hs
  rw [hs'] at hfull
  have hfull' : ramp [a,b,c,d,e] s=
      s-pos (s-a)-pos (s-b)-pos (s-c)-pos (s-d)-pos (s-e) := by omega
  have ha := hn a (by simp)
  have hb := hn b (by simp)
  have hc := hn c (by simp)
  have hd := hn d (by simp)
  have he := hn e (by simp)
  have hsa := hsc a (by simp)
  have hsb := hsc b (by simp)
  have hsc' := hsc c (by simp)
  have hsd := hsc d (by simp)
  have hse := hsc e (by simp)
  simp [List.pairwise_cons] at hp hpc
  unfold actualP2cube
  rw [hfull']
  simp (disch := omega) only [short_triple,short_semiprime,short_prime]
  exact P2_cubic_identity s (pos (s-a)) (pos (s-b)) (pos (s-c)) (pos (s-d)) (pos (s-e))

/-- Exact arithmetic counterexample on the specified genuine abstract
    five-tuple X=(.2)^5, s=.21. With denominator 100 the cubic change
    is -60, i.e. -60/10^6, NOT zero. This evaluates actual truncated
    subset ramp terms of all ranks involved. -/
theorem equal_five_actual_cubic_counterexample :
    actualP2cube 100 21 20 20 20 20 20 = -60 := by decide

/-- Valid actual P1 single-active comparison on its own three
    factor chamber: if only one coordinate is active, net cube zero. -/
def actualP1cube (L s a b c : Int) : Int :=
  -cube (ramp [a,b,c] s)+cube (ramp [a,L-a] s)+
    cube (ramp [b,L-b] s)+cube (ramp [c,L-c] s)-2*cube (ramp [L] s)

/-- Actual P1 single active trade preserves the cubic observable
    when the source and collapsed complements satisfy the stated
    cutoff geometry, and no two source singletons are active together. -/
theorem actual_P1_cubic_preserved (L s a b c : Int)
    (hs : 0≤s) (hL : s≤L)
    (hn : ∀ x∈([a,b,c]:List Int),0≤x)
    (hp : List.Pairwise (fun x y=>s≤x+y) [a,b,c])
    (hc : ∀ x∈([a,b,c]:List Int),s≤L-x)
    (h1 : pos (s-a)*pos (s-b)=0) (h2 : pos (s-a)*pos (s-c)=0)
    (h3 : pos (s-b)*pos (s-c)=0) :
    actualP1cube L s a b c=0 := by
  have hfull := single_active_ramp [a,b,c] s hn hp
  simp only [List.map_cons,List.sum_cons,List.map_nil,List.sum_nil,Int.add_zero] at hfull
  rw [show pos s=s by unfold pos; exact Int.max_eq_right hs] at hfull
  have hfull' : ramp [a,b,c] s=s-pos (s-a)-pos (s-b)-pos (s-c) := by omega
  have ha := hn a (by simp)
  have hb := hn b (by simp)
  have hc' := hn c (by simp)
  have hca := hc a (by simp)
  have hcb := hc b (by simp)
  have hcc := hc c (by simp)
  unfold actualP1cube
  rw [hfull']
  simp (disch := omega) only [short_semiprime,short_prime]
  exact P1_single_active_zero s (pos (s-a)) (pos (s-b)) (pos (s-c)) h1 h2 h3

theorem actual_P1_single_small_counterpart :
    actualP1cube 100 21 20 35 45=0 := by decide

/- Correct rough count change in P2. -/
def choose2 (c : Nat) : Nat := c*(c-1)/2

def DeltaU (c : Nat) : Int :=
  (if c=5 then 1 else 0)-(choose2 c:Int)+3*(c:Int)-6

/-- Full exact c=0..5 table, including the otherwise omitted low
    rough-count classes. -/
theorem P2_rough_table :
    (List.range 6).map DeltaU=[-6,-3,-1,0,0,0] := by decide

theorem P2_rough_sign_classes (c : Nat) (h : c≤5) :
    DeltaU c≤0 ∧ (DeltaU c=0 ↔ 3≤c) ∧ (DeltaU c<0 ↔ c≤2) := by
  have hh : c=0∨c=1∨c=2∨c=3∨c=4∨c=5 := by omega
  rcases hh with h|h|h|h|h|h <;> rw [h] <;> decide

def roughUnit (r : Int) (xs : List Int) : Int :=
  if xs.all (fun a => decide (r≤a)) then 1 else 0

def actualP2rough (L r a b c d e : Int) : Int :=
  roughUnit r [a,b,c,d,e]
  -(roughUnit r [a,b,L-a-b]+roughUnit r [a,c,L-a-c]+
    roughUnit r [a,d,L-a-d]+roughUnit r [a,e,L-a-e]+
    roughUnit r [b,c,L-b-c]+roughUnit r [b,d,L-b-d]+
    roughUnit r [b,e,L-b-e]+roughUnit r [c,d,L-c-d]+
    roughUnit r [c,e,L-c-e]+roughUnit r [d,e,L-d-e])
  +3*(roughUnit r [a,L-a]+roughUnit r [b,L-b]+
    roughUnit r [c,L-c]+roughUnit r [d,L-d]+roughUnit r [e,L-e])
  -6*roughUnit r [L]

/-- At rough cutoff r=1/4, equal five-tuple loses all SIX unsigned
    units, not merely the outgoing triple mass. At r=1/5 exact
    equality with the rough cutoff instead keeps all slots. -/
theorem quarter_rough_counterexample :
    actualP2rough 100 25 20 20 20 20 20 = -6 ∧
    actualP2rough 100 20 20 20 20 20 20 = 0 := by decide

/- Cap4 contradiction. The independently provided integral bound
   J≤332012042779/10^12 is an INPUT to this purely rational theorem. -/

/-- Exact certified rational comparison, no continuum integration claimed. -/
theorem J_rational_bound : (3:Nat)*332012042779 < 10^12 := by decide

/-- If J=j/d with d,j positive and satisfies the supplied rational
    upper bound, then rho=1+1/J MUST be >4. Thus this proposed
    normalization cannot simultaneously claim the same layer cap 4. -/
theorem normalized_layer_cap_exceeds_four (j d : Nat)
    (_hj : 0<j) (hd : 0<d) (hJ : j*10^12≤332012042779*d) :
    3*j<d ∧ 4*j<j+d := by
  constructor <;> omega

end PR4AuditCubic
