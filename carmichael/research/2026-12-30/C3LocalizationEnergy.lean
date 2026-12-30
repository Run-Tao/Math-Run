import Std

/-!
# C3-14 exact near-critical localization for collision-energy work

Pure linear inequalities, after integer scaling; not the analytic counting result.
-/ 
namespace C3LocalizationEnergy
set_option maxHeartbeats 1000000
set_option linter.unusedVariables false

/-- The L1 sector cannot exceed 12/35, using R and HB1. -/
theorem lattice1_bound (a b c m X t : Int)
    (vol : a+b+c+3*m ≤ X) (h1 : t ≤ b+m) (hbc : b≤c)
    (hL1 : t≤3*a) (hR : 6*t≤a-3*b+4*c+9*m) :
    35*t≤12*X := by omega

/-- The V sector cannot exceed 12/35, using R and HB1. -/
theorem old_V_bound (a b c m X t : Int)
    (vol : a+b+c+3*m ≤ X) (h1 : t ≤ b+m) (hbc : b≤c)
    (hV : 3*t≤3*a+b+c+2*m) (hR : 6*t≤a-3*b+4*c+9*m) :
    35*t≤12*X := by omega

/-- On the raw branch, the elementary divisor estimate F suffices. -/
theorem raw_L2_bound (a b c m X t : Int)
    (vol : a+b+c+3*m ≤ X) (h1 : t ≤ b+m)
    (hF : t≤c+m) (hL2 : 3*t≤3*a+2*c+2*m)
    (raw : 0≤a-3*b-2*c+3*m) :
    35*t≤12*X := by omega

/-- A nonnegative slack budget in the only remaining critical branch.
Slack in U and L2 is cleared by 3, slack in R by 6. -/
theorem slack_budget (a b c m X t : Int) :
    58*X-169*t =
      58*(X-a-b-c-3*m)+79*(b+m-t)
      +(6*a+2*m-3*t)+15*(3*a+2*c+2*m-3*t)
      +7*(a-3*b+4*c+9*m-6*t) := by omega

/-- Explicit absolute coordinate deviation bounds, in terms of tau gap D.
Multiply the real normalized inequality |alpha-alpha_*| by 169X:
D=58X-169t.
-/
theorem concentrated (a b c m X t : Int)
    (vol : a+b+c+3*m≤X) (h1 : t≤b+m)
    (hU : 3*t≤6*a+2*m) (hL2 : 3*t≤3*a+2*c+2*m)
    (hR : 6*t≤a-3*b+4*c+9*m) :
    let D := 58*X-169*t
    0≤D ∧
    7*(18*X-169*a)≤8*D ∧ 169*a-18*X≤23*D ∧
    25*X-169*b≤15*D ∧ 70*(169*b-25*X)≤133*D ∧
    27*X-169*c≤50*D ∧ 21*(169*c-27*X)≤133*D ∧
    70*(33*X-169*m)≤203*D ∧ 169*m-33*X≤14*D := by
  dsimp
  omega

theorem separation_of_branch_caps : (58 : Int)*35-12*169=2 := by decide

#print axioms lattice1_bound
#print axioms old_V_bound
#print axioms raw_L2_bound
#print axioms concentrated
end C3LocalizationEnergy

