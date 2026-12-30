import Std
namespace C3WingLocalization
set_option maxHeartbeats 2000000
set_option linter.unusedVariables false
/-! Integer-scaled linear certificates only. Analytic counting not formalized. -/

structure Common (a b c m X e : Int) : Prop where
  he : 0 ≤ e
  vol : a+b+c+3*m ≤ X
  gap : b ≤ c
  hb1 : 12*X-35*e ≤ 35*(b+m)

structure RLive (a b c m X e : Int) extends Common a b c m X e : Prop where
  squareR : 6*(12*X-35*e) ≤ 35*(a-3*b+4*c+9*m)

-- a,b,c,m are normalized by X; e/X denotes the fixed target decrement.
-- Each row proves both upper and lower deviations, with all factors cleared.
theorem L1_a (a b c m X e : Int) (B : RLive a b c m X e)
    (hL1 : 12*X-35*e ≤ 105*a) :
    -875*e ≤ 3*(35*a-4*X) ∧ 3*(35*a-4*X) ≤ 875*e := by
  have h0:= B.he
  have h1:= B.vol
  have h2:= B.gap
  have h3:= B.hb1
  have h4:= B.squareR
  have h5:= hL1
  omega

theorem L1_b (a b c m X e : Int) (B : RLive a b c m X e)
    (hL1 : 12*X-35*e ≤ 105*a) :
    -875*e ≤ 3*(35*b-5*X) ∧ 3*(35*b-5*X) ≤ 875*e := by
  have h0:= B.he
  have h1:= B.vol
  have h2:= B.gap
  have h3:= B.hb1
  have h4:= B.squareR
  have h5:= hL1
  omega

theorem L1_c (a b c m X e : Int) (B : RLive a b c m X e)
    (hL1 : 12*X-35*e ≤ 105*a) :
    -875*e ≤ 3*(35*c-5*X) ∧ 3*(35*c-5*X) ≤ 875*e := by
  have h0:= B.he
  have h1:= B.vol
  have h2:= B.gap
  have h3:= B.hb1
  have h4:= B.squareR
  have h5:= hL1
  omega

theorem L1_m (a b c m X e : Int) (B : RLive a b c m X e)
    (hL1 : 12*X-35*e ≤ 105*a) :
    -875*e ≤ 3*(35*m-7*X) ∧ 3*(35*m-7*X) ≤ 875*e := by
  have h0:= B.he
  have h1:= B.vol
  have h2:= B.gap
  have h3:= B.hb1
  have h4:= B.squareR
  have h5:= hL1
  omega

theorem V_a (a b c m X e : Int) (B : RLive a b c m X e)
    (hV : 3*(12*X-35*e) ≤ 35*(3*a+b+c+2*m)) :
    -700*e ≤ 1*(35*a-4*X) ∧ 1*(35*a-4*X) ≤ 700*e := by
  have h0:= B.he
  have h1:= B.vol
  have h2:= B.gap
  have h3:= B.hb1
  have h4:= B.squareR
  have h5:= hV
  omega

theorem V_b (a b c m X e : Int) (B : RLive a b c m X e)
    (hV : 3*(12*X-35*e) ≤ 35*(3*a+b+c+2*m)) :
    -700*e ≤ 1*(35*b-5*X) ∧ 1*(35*b-5*X) ≤ 700*e := by
  have h0:= B.he
  have h1:= B.vol
  have h2:= B.gap
  have h3:= B.hb1
  have h4:= B.squareR
  have h5:= hV
  omega

theorem V_c (a b c m X e : Int) (B : RLive a b c m X e)
    (hV : 3*(12*X-35*e) ≤ 35*(3*a+b+c+2*m)) :
    -700*e ≤ 1*(35*c-5*X) ∧ 1*(35*c-5*X) ≤ 700*e := by
  have h0:= B.he
  have h1:= B.vol
  have h2:= B.gap
  have h3:= B.hb1
  have h4:= B.squareR
  have h5:= hV
  omega

theorem V_m (a b c m X e : Int) (B : RLive a b c m X e)
    (hV : 3*(12*X-35*e) ≤ 35*(3*a+b+c+2*m)) :
    -700*e ≤ 1*(35*m-7*X) ∧ 1*(35*m-7*X) ≤ 700*e := by
  have h0:= B.he
  have h1:= B.vol
  have h2:= B.gap
  have h3:= B.hb1
  have h4:= B.squareR
  have h5:= hV
  omega

theorem raw_a (a b c m X e : Int) (B : Common a b c m X e)
    (hF : 12*X-35*e ≤ 35*(c+m)) (hL2 : 3*(12*X-35*e) ≤ 35*(3*a+2*c+2*m)) (hEF : 0 ≤ a-3*b-2*c+3*m) :
    -350*e ≤ 3*(35*a-4*X) ∧ 3*(35*a-4*X) ≤ 350*e := by
  have h0:= B.he
  have h1:= B.vol
  have h2:= B.gap
  have h3:= B.hb1
  have h4:= hF
  have h5:= hL2
  have h6:= hEF
  omega

theorem raw_b (a b c m X e : Int) (B : Common a b c m X e)
    (hF : 12*X-35*e ≤ 35*(c+m)) (hL2 : 3*(12*X-35*e) ≤ 35*(3*a+2*c+2*m)) (hEF : 0 ≤ a-3*b-2*c+3*m) :
    -350*e ≤ 3*(35*b-5*X) ∧ 3*(35*b-5*X) ≤ 350*e := by
  have h0:= B.he
  have h1:= B.vol
  have h2:= B.gap
  have h3:= B.hb1
  have h4:= hF
  have h5:= hL2
  have h6:= hEF
  omega

theorem raw_c (a b c m X e : Int) (B : Common a b c m X e)
    (hF : 12*X-35*e ≤ 35*(c+m)) (hL2 : 3*(12*X-35*e) ≤ 35*(3*a+2*c+2*m)) (hEF : 0 ≤ a-3*b-2*c+3*m) :
    -350*e ≤ 3*(35*c-5*X) ∧ 3*(35*c-5*X) ≤ 350*e := by
  have h0:= B.he
  have h1:= B.vol
  have h2:= B.gap
  have h3:= B.hb1
  have h4:= hF
  have h5:= hL2
  have h6:= hEF
  omega

theorem raw_m (a b c m X e : Int) (B : Common a b c m X e)
    (hF : 12*X-35*e ≤ 35*(c+m)) (hL2 : 3*(12*X-35*e) ≤ 35*(3*a+2*c+2*m)) (hEF : 0 ≤ a-3*b-2*c+3*m) :
    -350*e ≤ 3*(35*m-7*X) ∧ 3*(35*m-7*X) ≤ 350*e := by
  have h0:= B.he
  have h1:= B.vol
  have h2:= B.gap
  have h3:= B.hb1
  have h4:= hF
  have h5:= hL2
  have h6:= hEF
  omega

theorem dense_a (a b c m X e : Int) (B : RLive a b c m X e)
    (hN : 8*(12*X-35*e) ≤ 35*(9*a+5*c+5*m)) :
    -10500*e ≤ 1*(35*a-4*X) ∧ 1*(35*a-4*X) ≤ 10500*e := by
  have h0:= B.he
  have h1:= B.vol
  have h2:= B.gap
  have h3:= B.hb1
  have h4:= B.squareR
  have h5:= hN
  omega

theorem dense_b (a b c m X e : Int) (B : RLive a b c m X e)
    (hN : 8*(12*X-35*e) ≤ 35*(9*a+5*c+5*m)) :
    -10500*e ≤ 1*(35*b-5*X) ∧ 1*(35*b-5*X) ≤ 10500*e := by
  have h0:= B.he
  have h1:= B.vol
  have h2:= B.gap
  have h3:= B.hb1
  have h4:= B.squareR
  have h5:= hN
  omega

theorem dense_c (a b c m X e : Int) (B : RLive a b c m X e)
    (hN : 8*(12*X-35*e) ≤ 35*(9*a+5*c+5*m)) :
    -10500*e ≤ 1*(35*c-5*X) ∧ 1*(35*c-5*X) ≤ 10500*e := by
  have h0:= B.he
  have h1:= B.vol
  have h2:= B.gap
  have h3:= B.hb1
  have h4:= B.squareR
  have h5:= hN
  omega

theorem dense_m (a b c m X e : Int) (B : RLive a b c m X e)
    (hN : 8*(12*X-35*e) ≤ 35*(9*a+5*c+5*m)) :
    -10500*e ≤ 1*(35*m-7*X) ∧ 1*(35*m-7*X) ≤ 10500*e := by
  have h0:= B.he
  have h1:= B.vol
  have h2:= B.gap
  have h3:= B.hb1
  have h4:= B.squareR
  have h5:= hN
  omega

end C3WingLocalization

