import Std
namespace SparseFourierFinite

def f4 (j : Nat) : Nat := if j % 4 < 2 then 2 else 0
def r4 (j : Nat) : Nat := (j+2)%4

theorem f4_values : (List.range 4).map f4 = [2,2,0,0] := by decide
theorem f4_mass : ((List.range 4).map f4).sum = 4 := by decide
theorem f4_zero_overlap :
    ((List.range 4).map (fun j => f4 j * f4 (r4 j))).sum = 0 := by decide
theorem power_order4 : (2*1)%4 ≠ 0 ∧ (4*1)%4 = 0 := by decide

-- Both primitive generators on C202 have high order numerically,
-- but their short quotient exponent 101 has order exactly 2.
theorem high_generator_orders :
    202 / Nat.gcd 202 1 = 202 ∧ 202 / Nat.gcd 202 102 = 101 := by decide
theorem short_relation_c202 :
    (102-1)%202 = 101 ∧ (101*2)%202 = 0 ∧ 101%202 ≠ 0 := by decide
theorem collision_c202 :
    (102+102)%202 = (1+1)%202 := by decide

#print axioms f4_values
#print axioms f4_mass
#print axioms f4_zero_overlap
#print axioms power_order4
#print axioms high_generator_orders
#print axioms short_relation_c202
#print axioms collision_c202
end SparseFourierFinite

