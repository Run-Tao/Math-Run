import Std

/- Exact local exponent comparisons for the C3 mixed norm product bounds.
   Arithmetic root-class and actual point counting remain external to this file. -/
namespace C3MixedProduct

theorem propagated_exponent_sum
    (eP e1 e2 f : Nat) :
    max (max e1 e2) f +
      max (max (min e1 e2) (min eP (max e1 e2))) f
        + 2 * min (min e1 e2) (min eP (e1+e2))
        + min (min eP (e1+e2)) f
        + min (min e1 e2) f
       ≥ e1+e2+min eP (e1+e2)+f := by omega

theorem dual_second_index_exponent
    (f e1 e2 : Nat) :
    max (f+max e1 e2) (e1+e2)
      = f+e1+e2-min f (min e1 e2) := by omega

theorem mixed_second_index_exponent
    (f eP e1 e2 loss : Nat) :
    max (f+max (eP-loss) (max e1 e2)) (e1+e2)
        + loss + min f (min e1 e2)
      ≥ f+max eP (e1+e2) := by omega

theorem mixed_product_pruning_exponents
    (t rp rd w z delta delta0 : Int)
    (ht : t>0) (hz : z≥0) (h0 : 2*delta0<t)
    (hw : w≤6*t+2*delta0)
    (hprod : rp+rd≥3*t+delta) :
    5*t+w < 12*t ∧
    10*t-z < 12*t ∧ 10*t < 12*t ∧
    15*t-rp-rd ≤ 12*t-delta := by omega

#print axioms propagated_exponent_sum
#print axioms dual_second_index_exponent
#print axioms mixed_second_index_exponent
end C3MixedProduct
